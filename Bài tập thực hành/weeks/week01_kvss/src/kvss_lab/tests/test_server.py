"""
Unit tests for KVSS server module.
"""

import socket
import threading
import time
import pytest

from kvss.server import KVSSServer
from kvss.protocol import PROTOCOL_VERSION, StatusCode


@pytest.fixture(scope="function")
def server():
    """Fixture to create and start a test server."""
    test_server = KVSSServer(host="127.0.0.1", port=5001)
    
    # Start server in a separate thread
    server_thread = threading.Thread(target=test_server.start, daemon=True)
    server_thread.start()
    time.sleep(0.5)  # Give server time to start
    
    yield test_server
    
    # Cleanup
    test_server.stop()
    time.sleep(0.2)  # Give time to close the socket


def send_command(command: str, port: int = 5001) -> str:
    """
    Helper function to send a command to the server.
    
    Args:
        command: Command string (without protocol version)
        port: Server port
        
    Returns:
        Server response
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect(("127.0.0.1", port))
        request = f"{PROTOCOL_VERSION} {command}\n"
        sock.sendall(request.encode('utf-8'))
        
        buffer = ""
        while '\n' not in buffer:
            data = sock.recv(1024).decode('utf-8')
            if not data:
                break
            buffer += data
        
        return buffer.strip()


class TestServerOperations:
    """Tests for basic server operations."""
    
    def test_put_and_get(self, server):
        """Test PUT followed by GET."""
        # PUT a value
        response = send_command("PUT testkey testvalue")
        assert response.startswith("201 CREATED")
        
        # GET the value
        response = send_command("GET testkey")
        assert response == "200 OK testvalue"
    
    def test_get_nonexistent_key(self, server):
        """Test GET for a key that doesn't exist."""
        response = send_command("GET nonexistent")
        assert response.startswith("404 NOT_FOUND")
    
    def test_del_existing_key(self, server):
        """Test DEL for an existing key."""
        # PUT a value
        send_command("PUT delkey delvalue")
        
        # DEL the key
        response = send_command("DEL delkey")
        assert response.startswith("204 NO_CONTENT")
        
        # Verify it's gone
        response = send_command("GET delkey")
        assert response.startswith("404 NOT_FOUND")
    
    def test_del_nonexistent_key(self, server):
        """Test DEL for a key that doesn't exist."""
        response = send_command("DEL nonexistent")
        assert response.startswith("404 NOT_FOUND")
    
    def test_stats_command(self, server):
        """Test STATS command."""
        response = send_command("STATS")
        assert response.startswith("200 OK")
        assert "requests=" in response
        assert "clients=" in response
        assert "keys=" in response
    
    def test_put_multiword_value(self, server):
        """Test PUT with value containing spaces."""
        send_command("PUT key hello world from kvss")
        response = send_command("GET key")
        assert response == "200 OK hello world from kvss"
    
    def test_invalid_command(self, server):
        """Test invalid command returns BAD_REQUEST."""
        response = send_command("INVALID key")
        assert response.startswith("400 BAD_REQUEST")
    
    def test_wrong_version(self, server):
        """Test wrong protocol version returns UPGRADE_REQUIRED."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.connect(("127.0.0.1", 5001))
            request = "KV/2.0 GET key\n"
            sock.sendall(request.encode('utf-8'))
            
            response = sock.recv(1024).decode('utf-8').strip()
            assert response.startswith("426 UPGRADE_REQUIRED")
    
    def test_quit_command(self, server):
        """Test QUIT command closes connection."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.connect(("127.0.0.1", 5001))
            request = f"{PROTOCOL_VERSION} QUIT\n"
            sock.sendall(request.encode('utf-8'))
            
            response = sock.recv(1024).decode('utf-8').strip()
            assert response.startswith("200 OK")


class TestConcurrentAccess:
    """Tests for concurrent client access."""
    
    def test_multiple_clients_concurrent(self, server):
        """Test multiple clients can connect and operate concurrently."""
        results = []
        
        def client_task(client_id: int):
            try:
                # Each client PUTs and GETs its own key
                key = f"key{client_id}"
                value = f"value{client_id}"
                
                send_command(f"PUT {key} {value}")
                response = send_command(f"GET {key}")
                
                results.append((client_id, response))
            except Exception as e:
                results.append((client_id, f"Error: {e}"))
        
        # Create 5 concurrent clients
        threads = []
        for i in range(5):
            thread = threading.Thread(target=client_task, args=(i,))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Verify all clients succeeded
        assert len(results) == 5
        for client_id, response in results:
            assert response == f"200 OK value{client_id}"
    
    def test_concurrent_updates_same_key(self, server):
        """Test concurrent updates to the same key."""
        def update_task(value: str):
            send_command(f"PUT sharedkey {value}")
        
        threads = []
        for i in range(10):
            thread = threading.Thread(target=update_task, args=(f"value{i}",))
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        # Key should exist with one of the values
        response = send_command("GET sharedkey")
        assert response.startswith("200 OK value")
