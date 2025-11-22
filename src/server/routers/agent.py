from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from src.agent.core import Agent
from src.llm.client import LLMClient
from src.agent.memory import Memory

router = APIRouter(prefix="/api/agent", tags=["agent"])

# Initialize agent (singleton for now)
# Use Z.ai configuration
llm_client = LLMClient(
    model="openai/glm-4",
    api_key="82393bc94f934657889f47659ff7bac1.5DfU2TpiH3B2dndm",
    api_base="https://open.bigmodel.cn/api/paas/v4/"
)
agent = Agent(llm=llm_client)

@router.websocket("/ws")
async def agent_websocket(websocket: WebSocket):
    await websocket.accept()
    
    try:
        while True:
            data = await websocket.receive_text()
            
            # Send user message to agent
            # Note: The current Agent.run method is synchronous-ish in its return (it waits for full response).
            # For a real IDE, we'd want streaming. 
            # For now, we'll await the full response and send it back.
            
            response = await agent.run(data)
            await websocket.send_text(response)
            
    except WebSocketDisconnect:
        print("Agent WebSocket disconnected")
    except Exception as e:
        print(f"Error in agent websocket: {e}")
        await websocket.close()
