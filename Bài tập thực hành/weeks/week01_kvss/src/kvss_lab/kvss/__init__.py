"""
KVSS - A simple TCP-based key-value store server.

This package provides a multi-client TCP server with a line-based protocol
for storing and retrieving key-value pairs in memory.
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from .protocol import (
    PROTOCOL_VERSION,
    Command,
    StatusCode,
    parse_request,
    build_response,
)

__all__ = [
    "PROTOCOL_VERSION",
    "Command",
    "StatusCode",
    "parse_request",
    "build_response",
]
