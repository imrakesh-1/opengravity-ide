from typing import List, Dict, Any, Optional
import litellm
from tenacity import retry, stop_after_attempt, wait_exponential

class LLMClient:
    def __init__(self, model: str = "openai/glm-4", api_key: str = "82393bc94f934657889f47659ff7bac1.5DfU2TpiH3B2dndm", api_base: str = "https://open.bigmodel.cn/api/paas/v4/"):
        self.model = model
        self.api_key = api_key
        self.api_base = api_base

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
    async def chat(self, messages: List[Dict[str, str]], tools: Optional[List[Dict]] = None) -> Any:
        """
        Send a chat completion request to the LLM.
        """
        try:
            response = await litellm.acompletion(
                model=self.model,
                messages=messages,
                tools=tools,
                tool_choice="auto" if tools else None,
                api_key=self.api_key,
                base_url=self.api_base,
                temperature=0.1
            )
            return response.choices[0].message
        except Exception as e:
            print(f"Error calling LLM: {e}")
            raise e

