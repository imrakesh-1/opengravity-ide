from typing import List, Dict

class Memory:
    def __init__(self, system_prompt: str):
        self.messages: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt}
        ]

    def add_message(self, role: str, content: str, **kwargs):
        message = {"role": role, "content": content}
        message.update(kwargs)
        self.messages.append(message)

    def add_tool_call(self, tool_calls: List):
        # This handles the assistant's message that includes tool calls
        self.messages.append({
            "role": "assistant",
            "tool_calls": tool_calls,
            "content": "" # Content is usually empty when tool_calls are present
        })

    def get_messages(self) -> List[Dict[str, str]]:
        return self.messages
