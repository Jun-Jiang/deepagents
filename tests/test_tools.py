import pytest
from deepagents.tools import write_file, write_todos

def test_write_todos_is_tool():
    """Tests that the write_todos function is a tool."""
    assert hasattr(write_todos, 'tool_call_schema')

def test_write_file_is_tool():
    """Tests that the write_file function is a tool."""
    assert hasattr(write_file, 'tool_call_schema'), "write_file should be a tool"
