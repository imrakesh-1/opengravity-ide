import subprocess
from typing import Dict, Any
from src.tools.base import BaseTool

class RunCommandTool(BaseTool):
    name = "run_command"
    description = "Run a shell command."
    parameters = {
        "type": "object",
        "properties": {
            "command": {"type": "string", "description": "The command to run."}
        },
        "required": ["command"],
    }

    def execute(self, command: str) -> str:
        # TODO: Add human-in-the-loop check here for dangerous commands
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True, text=True, timeout=30
            )
            if result.returncode == 0:
                return result.stdout
            else:
                return f"Error: {result.stderr}"
        except Exception as e:
            return f"Exception running command: {e}"
