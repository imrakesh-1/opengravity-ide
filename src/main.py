import sys
import asyncio
from src.ui.cli import CLI
from src.agent.core import Agent
from src.llm.client import LLMClient
from dotenv import load_dotenv

load_dotenv()

async def main():
    # Initialize components
    # Defaulting to ollama/llama3 for now, but configurable
    llm_client = LLMClient(model="ollama/llama3") 
    agent = Agent(llm=llm_client)
    cli = CLI(agent=agent)

    await cli.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
