"""
Protocol definition for KVSS.

Request format: KV/1.0 COMMAND [key] [value]
Response format: STATUS_CODE MESSAGE [data]
"""

from enum import Enum
from typing import Optional


PROTOCOL_VERSION = "KV/1.0"


class Command(str, Enum):
    """Valid commands in the KVSS protocol."""
    PUT = "PUT"
    GET = "GET"
    DEL = "DEL"
    STATS = "STATS"
    QUIT = "QUIT"


class StatusCode(int, Enum):
    """HTTP-like status codes for responses."""
    OK = 200
    CREATED = 201
    NO_CONTENT = 204
    BAD_REQUEST = 400
    NOT_FOUND = 404
    UPGRADE_REQUIRED = 426
    INTERNAL_ERROR = 500


STATUS_MESSAGES = {
    StatusCode.OK: "OK",
    StatusCode.CREATED: "CREATED",
    StatusCode.NO_CONTENT: "NO_CONTENT",
    StatusCode.BAD_REQUEST: "BAD_REQUEST",
    StatusCode.NOT_FOUND: "NOT_FOUND",
    StatusCode.UPGRADE_REQUIRED: "UPGRADE_REQUIRED",
    StatusCode.INTERNAL_ERROR: "INTERNAL_ERROR",
}


def parse_request(line: str) -> tuple[Optional[Command], list[str], Optional[StatusCode]]:
    """
    Parse a request line.
    
    Args:
        line: Request line (e.g., "KV/1.0 PUT key value")
    
    Returns:
        Tuple of (command, args, error_code)
        If parsing succeeds: (Command, [args], None)
        If parsing fails: (None, [], StatusCode)
        
    For PUT commands with multi-word values, args will be ["key", "word1", "word2", ...]
    """
    parts = line.strip().split()
    
    if not parts:
        return None, [], StatusCode.BAD_REQUEST
    
    # Check protocol version
    if parts[0] != PROTOCOL_VERSION:
        return None, [], StatusCode.UPGRADE_REQUIRED
    
    if len(parts) < 2:
        return None, [], StatusCode.BAD_REQUEST
    
    # Parse command and arguments
    command_str = parts[1].upper()
    
    try:
        command = Command(command_str)
    except ValueError:
        return None, [], StatusCode.BAD_REQUEST
    
    # All remaining parts after command are arguments
    args = parts[2:] if len(parts) > 2 else []
    return command, args, None


def build_response(status: StatusCode, data: str = "") -> str:
    """
    Build a response line.
    
    Args:
        status: Status code
        data: Optional data to include in response
    
    Returns:
        Response line (e.g., "200 OK" or "200 OK value")
    """
    message = STATUS_MESSAGES.get(status, "UNKNOWN")
    if data:
        return f"{status.value} {message} {data}\n"
    return f"{status.value} {message}\n"
