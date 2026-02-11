"""
KVSS TCP Client - Command-line client for key-value store.

Connects to KVSS server and sends commands from stdin or arguments.
"""

import socket
import sys
from typing import Optional

from .protocol import PROTOCOL_VERSION


class KVSSClient:
    """TCP client for interacting with KVSS server."""
    
    def __init__(self, host: str = "127.0.0.1", port: int = 5000):
        """
        Initialize the client.
        
        Args:
            host: Server host address
            port: Server port number
        """
        self.host = host
        self.port = port
        self.socket: Optional[socket.socket] = None
    
    def connect(self) -> None:
        """Establish connection to the server."""
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.host, self.port))
        print(f"Connected to {self.host}:{self.port}")
    
    def send_command(self, command: str) -> str:
        """
        Send a command to the server and receive response.
        
        Args:
            command: Command string (without protocol version)
            
        Returns:
            Server response string
        """
        if not self.socket:
            raise RuntimeError("Not connected to server")
        
        # Build request with protocol version
        request = f"{PROTOCOL_VERSION} {command}\n"
        self.socket.sendall(request.encode('utf-8'))
        
        # Receive response
        buffer = ""
        while '\n' not in buffer:
            data = self.socket.recv(1024).decode('utf-8')
            if not data:
                raise ConnectionError("Connection closed by server")
            buffer += data
        
        response = buffer.split('\n', 1)[0]
        return response
    
    def close(self) -> None:
        """Close the connection to the server."""
        if self.socket:
            self.socket.close()
            self.socket = None
            print("Connection closed")
    
    def interactive_mode(self) -> None:
        """Run in interactive mode, reading commands from stdin."""
        print("KVSS Client - Interactive Mode")
        print("Commands: PUT <key> <value>, GET <key>, DEL <key>, STATS, QUIT")
        print("=" * 60)
        
        try:
            while True:
                try:
                    command = input("> ").strip()
                    if not command:
                        continue
                    
                    response = self.send_command(command)
                    print(response)
                    
                    # Exit on QUIT
                    if command.upper().startswith("QUIT"):
                        break
                        
                except EOFError:
                    print("\nExiting...")
                    break
                except Exception as e:
                    print(f"Error: {e}")
                    break
        finally:
            self.close()


def main():
    """Main entry point for the client."""
    import argparse
    
    parser = argparse.ArgumentParser(description="KVSS TCP Client")
    parser.add_argument("--host", default="127.0.0.1", help="Server host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=5000, help="Server port (default: 5000)")
    parser.add_argument("command", nargs="*", help="Command to execute (if not provided, enters interactive mode)")
    
    args = parser.parse_args()
    
    client = KVSSClient(host=args.host, port=args.port)
    
    try:
        client.connect()
        
        if args.command:
            # Single command mode
            command = " ".join(args.command)
            response = client.send_command(command)
            print(response)
            client.close()
        else:
            # Interactive mode
            client.interactive_mode()
            
    except ConnectionRefusedError:
        print(f"Error: Could not connect to {args.host}:{args.port}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
