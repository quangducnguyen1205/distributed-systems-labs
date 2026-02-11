"""
KVSS TCP Server - Multi-client key-value store server.

Handles multiple concurrent clients using threads, maintains an in-memory
dictionary protected by a lock, and logs all operations.
"""

import logging
import socket
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Dict

from .protocol import Command, StatusCode, build_response, parse_request


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class KVSSServer:
    """TCP server for key-value store with concurrent client handling."""
    
    def __init__(self, host: str = "127.0.0.1", port: int = 5000, max_workers: int = 10):
        """
        Initialize the server.
        
        Args:
            host: Host address to bind to
            port: Port number to listen on
            max_workers: Maximum number of concurrent client threads
        """
        self.host = host
        self.port = port
        self.max_workers = max_workers
        self.store: Dict[str, str] = {}
        self.lock = threading.Lock()
        self.stats = {"requests": 0, "clients": 0}
        self.running = False
        
    def handle_command(self, command: Command, args: list[str]) -> tuple[StatusCode, str]:
        """
        Execute a command and return status and data.
        
        Args:
            command: The command to execute
            args: Command arguments (for PUT: ["key", "word1", "word2", ...])
            
        Returns:
            Tuple of (StatusCode, data)
        """
        with self.lock:
            self.stats["requests"] += 1
            
            if command == Command.PUT:
                if len(args) < 2:
                    return StatusCode.BAD_REQUEST, ""
                # First arg is key, rest are value words
                key = args[0]
                value = " ".join(args[1:])
                self.store[key] = value
                logger.info(f"PUT key={key} value={value}")
                return StatusCode.CREATED, ""
            
            elif command == Command.GET:
                if len(args) < 1:
                    return StatusCode.BAD_REQUEST, ""
                key = args[0]
                value = self.store.get(key)
                if value is None:
                    logger.info(f"GET key={key} NOT_FOUND")
                    return StatusCode.NOT_FOUND, ""
                logger.info(f"GET key={key} value={value}")
                return StatusCode.OK, value
            
            elif command == Command.DEL:
                if len(args) < 1:
                    return StatusCode.BAD_REQUEST, ""
                key = args[0]
                if key in self.store:
                    del self.store[key]
                    logger.info(f"DEL key={key} deleted")
                    return StatusCode.NO_CONTENT, ""
                logger.info(f"DEL key={key} NOT_FOUND")
                return StatusCode.NOT_FOUND, ""
            
            elif command == Command.STATS:
                stats_str = f"requests={self.stats['requests']} clients={self.stats['clients']} keys={len(self.store)}"
                logger.info(f"STATS {stats_str}")
                return StatusCode.OK, stats_str
            
            elif command == Command.QUIT:
                logger.info("QUIT received")
                return StatusCode.OK, "Goodbye"
            
            return StatusCode.BAD_REQUEST, ""
    
    def handle_client(self, conn: socket.socket, addr: tuple[str, int]) -> None:
        """
        Handle a client connection.
        
        Keeps connection open for multiple commands until QUIT is received.
        Handles errors gracefully without closing the connection.
        
        Args:
            conn: Client socket connection
            addr: Client address tuple (host, port)
        """
        with self.lock:
            self.stats["clients"] += 1
        
        logger.info(f"Client connected from {addr}")
        
        try:
            with conn:
                buffer = ""
                while self.running:
                    try:
                        data = conn.recv(1024).decode('utf-8')
                        if not data:
                            # Client closed connection
                            break
                        
                        buffer += data
                        while '\n' in buffer:
                            line, buffer = buffer.split('\n', 1)
                            line = line.strip()
                            
                            if not line:
                                continue
                            
                            logger.info(f"[{addr}] Request: {line}")
                            
                            # Parse request
                            command, args, error = parse_request(line)
                            
                            if error:
                                # Send error response but keep connection open
                                response = build_response(error)
                                conn.sendall(response.encode('utf-8'))
                                logger.warning(f"[{addr}] Error: {error}")
                                continue
                            
                            # Handle QUIT - close connection after response
                            if command == Command.QUIT:
                                response = build_response(StatusCode.OK, "Goodbye")
                                conn.sendall(response.encode('utf-8'))
                                logger.info(f"[{addr}] Client disconnected (QUIT)")
                                return
                            
                            # Execute command
                            status, data = self.handle_command(command, args)
                            response = build_response(status, data)
                            conn.sendall(response.encode('utf-8'))
                    
                    except ConnectionResetError:
                        logger.warning(f"[{addr}] Connection reset by client")
                        break
                    except UnicodeDecodeError as e:
                        logger.error(f"[{addr}] Unicode decode error: {e}")
                        break
                        
        except Exception as e:
            logger.error(f"[{addr}] Error handling client: {e}")
        finally:
            logger.info(f"[{addr}] Connection closed")
    
    def start(self) -> None:
        """Start the server and listen for connections."""
        self.running = True
        
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen()
        
        logger.info(f"Server listening on {self.host}:{self.port}")
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            try:
                while self.running:
                    try:
                        self.server_socket.settimeout(1.0)  # Allow periodic checks
                        conn, addr = self.server_socket.accept()
                        executor.submit(self.handle_client, conn, addr)
                    except socket.timeout:
                        continue
                    except OSError as e:
                        if not self.running:
                            break
                        logger.error(f"Socket error: {e}")
            except KeyboardInterrupt:
                logger.info("Server shutting down...")
            finally:
                self.running = False
                self.server_socket.close()
    
    def stop(self) -> None:
        """Stop the server."""
        self.running = False
        if hasattr(self, 'server_socket'):
            self.server_socket.close()


def main():
    """Main entry point for running the server."""
    server = KVSSServer()
    server.start()


if __name__ == "__main__":
    main()
