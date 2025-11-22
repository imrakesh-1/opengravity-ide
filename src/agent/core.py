import json
from typing import List, Dict, Any
from src.llm.client import LLMClient
from src.agent.memory import Memory
from src.tools.base import BaseTool
from src.tools.filesystem import ReadFileTool, WriteFileTool, ListDirTool
from src.tools.terminal import RunCommandTool

class Agent:
    def __init__(self, llm: LLMClient):
        self.llm = llm
        self.memory = Memory(system_prompt="You are OpenGravity, an AI coding assistant. You are helpful, precise, and can write code. You have access to tools to read/write files and run commands. Use them when necessary.")
        self.tools: Dict[str, BaseTool] = {
            "read_file": ReadFileTool(),
            "write_file": WriteFileTool(),
            "list_dir": ListDirTool(),
            "run_command": RunCommandTool(),
        }

    async def run(self, user_input: str):
        """
        Main agent loop with tool execution.
        """
        self.memory.add_message("user", user_input)
        
        while True:
            tool_schemas = [t.to_schema() for t in self.tools.values()]
            response_message = await self.llm.chat(self.memory.get_messages(), tools=tool_schemas)
            
            # If the response has tool calls, we need to add it to memory differently or just append the object
            # The LLMClient returns a message object, we can just append it if it's compatible, 
            # but our Memory class expects dicts. Let's convert or handle it.
            # For simplicity in this MVP, we'll trust the LLMClient returns a compatible object or dict.
            # Actually, litellm returns a ModelResponse object. We should convert it to dict for our simple memory.
            
            if response_message.tool_calls:
                self.memory.add_tool_call(response_message.tool_calls)
                
                for tool_call in response_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    if function_name in self.tools:
                        tool = self.tools[function_name]
                        print(f"Executing tool: {function_name} with args: {function_args}")
                        result = tool.execute(**function_args)
                        
                        self.memory.add_message(
                            role="tool",
                            content=str(result),
                            tool_call_id=tool_call.id,
                            name=function_name
                        )
                    else:
                        self.memory.add_message(
                            role="tool",
                            content=f"Error: Tool {function_name} not found.",
                            tool_call_id=tool_call.id,
                            name=function_name
                        )
            else:
                content = response_message.content or ""
                self.memory.add_message("assistant", content)
                return content
