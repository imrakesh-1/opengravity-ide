import os
from typing import Dict, Any
from src.tools.base import BaseTool

class ReadFileTool(BaseTool):
    name = "read_file"
    description = "Read the contents of a file."
    parameters = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "The absolute path to the file."}
        },
        "required": ["path"],
    }

    def execute(self, path: str) -> str:
        try:
            with open(path, "r") as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {e}"

class WriteFileTool(BaseTool):
    name = "write_file"
    description = "Write content to a file."
    parameters = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "The absolute path to the file."},
            "content": {"type": "string", "description": "The content to write."}
        },
        "required": ["path", "content"],
    }

    def execute(self, path: str, content: str) -> str:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                f.write(content)
            return f"Successfully wrote to {path}"
        except Exception as e:
            return f"Error writing file: {e}"

class ListDirTool(BaseTool):
    name = "list_dir"
    description = "List contents of a directory."
    parameters = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "The absolute path to the directory."}
        },
        "required": ["path"],
    }

    def execute(self, path: str) -> str:
        try:
            return str(os.listdir(path))
        except Exception as e:
            return f"Error listing directory: {e}"
