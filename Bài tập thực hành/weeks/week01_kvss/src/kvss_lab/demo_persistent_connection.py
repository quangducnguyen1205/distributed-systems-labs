#!/usr/bin/env python3
"""
Demo script showing persistent connection behavior.
Run the server first: python -m kvss.server
Then run this script: python demo_persistent_connection.py
"""

import socket
import time

def send_and_receive(sock, command):
    """Send a command and receive response."""
    request = f"KV/1.0 {command}\n"
    sock.sendall(request.encode('utf-8'))
    
    buffer = ""
    while '\n' not in buffer:
        data = sock.recv(1024).decode('utf-8')
        if not data:
            break
        buffer += data
    
    return buffer.strip()

def main():
    print("=== KVSS Persistent Connection Demo ===\n")
    
    # Create a single connection
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect(("127.0.0.1", 5000))
        print("✓ Connected to server\n")
        
        # Send multiple commands on the same connection
        commands = [
            "PUT user Alice",
            "PUT message Hello World from KVSS",
            "GET user",
            "GET message",
            "DEL user",
            "GET user",  # Should return 404
            "STATS",
            "INVALID",  # Should return 400 but not close connection
            "GET message",  # Still works after error
            "QUIT"
        ]
        
        for i, cmd in enumerate(commands, 1):
            print(f"[{i}] Sending: {cmd}")
            response = send_and_receive(sock, cmd)
            print(f"    Response: {response}")
            time.sleep(0.1)
        
        print("\n✓ All commands executed on a single connection!")
        print("✓ Connection remained open even after errors (INVALID command)")

if __name__ == "__main__":
    try:
        main()
    except ConnectionRefusedError:
        print("Error: Server is not running!")
        print("Start the server first: python -m kvss.server")
    except Exception as e:
        print(f"Error: {e}")
