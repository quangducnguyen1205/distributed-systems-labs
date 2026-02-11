# KVSS - Key-Value Store Server

A simple TCP-based key-value store server written in Python with support for multiple concurrent clients.

## Features

- **TCP Protocol**: Line-based protocol with version `KV/1.0`
- **Multi-client Support**: Handles multiple clients concurrently using threads
- **In-memory Storage**: Fast key-value storage with thread-safe operations
- **Comprehensive Logging**: All operations are logged with timestamps
- **Simple Commands**: PUT, GET, DEL, STATS, and QUIT
- **HTTP-like Responses**: Status codes (200, 201, 400, 404, etc.)

## Installation

1. Clone the repository:
```bash
cd kvss_lab
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Server

Run the server on default host (127.0.0.1) and port (5000):

```bash
python -m kvss.server
```

The server will start and listen for incoming connections, logging all operations to the console.

### Using the Client

#### Interactive Mode

Start the client without arguments to enter interactive mode:

```bash
python -m kvss.client
```

Then enter commands:
```
> PUT mykey myvalue
201 CREATED
> GET mykey
200 OK myvalue
> DEL mykey
204 NO_CONTENT
> STATS
200 OK requests=3 clients=1 keys=0
> QUIT
200 OK Goodbye
```

#### Single Command Mode

Execute a single command and exit:

```bash
python -m kvss.client PUT name John
python -m kvss.client GET name
python -m kvss.client DEL name
```

#### Custom Host/Port

Connect to a different server:

```bash
python -m kvss.client --host 192.168.1.100 --port 8000
```

## Protocol Specification

### Request Format

```
KV/1.0 COMMAND [key] [value]
```

### Commands

- **PUT key value**: Store a key-value pair (returns 201 CREATED)
- **GET key**: Retrieve value for key (returns 200 OK with value, or 404 NOT_FOUND)
- **DEL key**: Delete a key (returns 204 NO_CONTENT, or 404 NOT_FOUND)
- **STATS**: Get server statistics (returns 200 OK with stats)
- **QUIT**: Close connection (returns 200 OK)

### Response Format

```
STATUS_CODE MESSAGE [data]
```

### Status Codes

- **200 OK**: Request succeeded
- **201 CREATED**: Key-value pair created
- **204 NO_CONTENT**: Deletion succeeded
- **400 BAD_REQUEST**: Invalid command or arguments
- **404 NOT_FOUND**: Key not found
- **426 UPGRADE_REQUIRED**: Wrong protocol version
- **500 INTERNAL_ERROR**: Server error

## Examples

### Python Example

```python
import socket

def send_command(command: str) -> str:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect(("127.0.0.1", 5000))
        request = f"KV/1.0 {command}\n"
        sock.sendall(request.encode('utf-8'))
        response = sock.recv(1024).decode('utf-8')
        return response.strip()

# Store a value
print(send_command("PUT username alice"))  # 201 CREATED

# Retrieve a value
print(send_command("GET username"))  # 200 OK alice

# Delete a value
print(send_command("DEL username"))  # 204 NO_CONTENT
```

## Running Tests

Run all tests with pytest:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Run specific test file:

```bash
pytest tests/test_protocol.py
pytest tests/test_server.py
```

### Test Coverage

The test suite covers:
- Protocol parsing and response building
- PUT/GET/DEL operations
- Invalid commands and wrong versions
- Concurrent client access
- Thread-safe operations

## Project Structure

```
kvss_lab/
├── kvss/
│   ├── __init__.py       # Package initialization
│   ├── server.py         # TCP server implementation
│   ├── client.py         # Command-line client
│   └── protocol.py       # Protocol definitions
├── tests/
│   ├── __init__.py
│   ├── test_protocol.py  # Protocol unit tests
│   └── test_server.py    # Server integration tests
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore patterns
└── README.md            # This file
```

## Architecture

### Server Architecture

- **Multi-threading**: Each client connection is handled in a separate thread using `ThreadPoolExecutor`
- **Thread Safety**: Shared dictionary is protected by `threading.Lock`
- **Graceful Shutdown**: Server can be stopped with Ctrl+C (KeyboardInterrupt)
- **Connection Management**: Automatic cleanup of client connections

### Protocol Design

- **Stateless**: Each request is independent
- **Line-based**: Simple text protocol with newline delimiters
- **Extensible**: Easy to add new commands
- **Version-aware**: Protocol version checking for compatibility

## Development

### Requirements

- Python 3.12+
- pytest 8.0+

### Code Style

- Type hints throughout
- Comprehensive docstrings
- Clear logging
- Under 150 lines per file

## License

This project is for educational purposes.

## Author

Created as a distributed systems lab exercise.
