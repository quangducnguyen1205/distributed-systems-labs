"""
Unit tests for KVSS protocol module.
"""

import pytest
from kvss.protocol import (
    Command,
    StatusCode,
    PROTOCOL_VERSION,
    parse_request,
    build_response,
)


class TestParseRequest:
    """Tests for parse_request function."""
    
    def test_valid_put_command(self):
        """Test parsing a valid PUT command."""
        command, args, error = parse_request("KV/1.0 PUT mykey myvalue")
        assert command == Command.PUT
        assert args == ["mykey", "myvalue"]
        assert error is None
    
    def test_valid_get_command(self):
        """Test parsing a valid GET command."""
        command, args, error = parse_request("KV/1.0 GET mykey")
        assert command == Command.GET
        assert args == ["mykey"]
        assert error is None
    
    def test_valid_del_command(self):
        """Test parsing a valid DEL command."""
        command, args, error = parse_request("KV/1.0 DEL mykey")
        assert command == Command.DEL
        assert args == ["mykey"]
        assert error is None
    
    def test_valid_stats_command(self):
        """Test parsing a valid STATS command."""
        command, args, error = parse_request("KV/1.0 STATS")
        assert command == Command.STATS
        assert args == []
        assert error is None
    
    def test_valid_quit_command(self):
        """Test parsing a valid QUIT command."""
        command, args, error = parse_request("KV/1.0 QUIT")
        assert command == Command.QUIT
        assert args == []
        assert error is None
    
    def test_put_with_multiword_value(self):
        """Test PUT command with value containing spaces."""
        command, args, error = parse_request("KV/1.0 PUT key hello world")
        assert command == Command.PUT
        assert args == ["key", "hello", "world"]
        assert error is None
    
    def test_invalid_version(self):
        """Test request with wrong protocol version."""
        command, args, error = parse_request("KV/2.0 GET key")
        assert command is None
        assert error == StatusCode.UPGRADE_REQUIRED
    
    def test_invalid_command(self):
        """Test request with invalid command."""
        command, args, error = parse_request("KV/1.0 INVALID key")
        assert command is None
        assert error == StatusCode.BAD_REQUEST
    
    def test_empty_request(self):
        """Test empty request line."""
        command, args, error = parse_request("")
        assert command is None
        assert error == StatusCode.BAD_REQUEST
    
    def test_version_only(self):
        """Test request with only version, no command."""
        command, args, error = parse_request("KV/1.0")
        assert command is None
        assert error == StatusCode.BAD_REQUEST
    
    def test_case_insensitive_command(self):
        """Test that commands are case-insensitive."""
        command, args, error = parse_request("KV/1.0 get mykey")
        assert command == Command.GET
        assert args == ["mykey"]
        assert error is None


class TestBuildResponse:
    """Tests for build_response function."""
    
    def test_response_with_data(self):
        """Test building response with data."""
        response = build_response(StatusCode.OK, "myvalue")
        assert response == "200 OK myvalue\n"
    
    def test_response_without_data(self):
        """Test building response without data."""
        response = build_response(StatusCode.CREATED)
        assert response == "201 CREATED\n"
    
    def test_not_found_response(self):
        """Test NOT_FOUND response."""
        response = build_response(StatusCode.NOT_FOUND)
        assert response == "404 NOT_FOUND\n"
    
    def test_bad_request_response(self):
        """Test BAD_REQUEST response."""
        response = build_response(StatusCode.BAD_REQUEST)
        assert response == "400 BAD_REQUEST\n"
    
    def test_upgrade_required_response(self):
        """Test UPGRADE_REQUIRED response."""
        response = build_response(StatusCode.UPGRADE_REQUIRED)
        assert response == "426 UPGRADE_REQUIRED\n"
