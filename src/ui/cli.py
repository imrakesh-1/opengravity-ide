import asyncio
from rich.console import Console
from rich.markdown import Markdown
from src.agent.core import Agent

console = Console()

class CLI:
    def __init__(self, agent: Agent):
        self.agent = agent

    async def start(self):
        console.print("[bold green]Welcome to OpenGravity![/bold green]")
        console.print("Type 'exit' or 'quit' to stop.")

        while True:
            user_input = console.input("\n[bold blue]You:[/bold blue] ")
            if user_input.lower() in ["exit", "quit"]:
                break

            with console.status("[bold yellow]Thinking...[/bold yellow]"):
                response = await self.agent.run(user_input)
            
            console.print("\n[bold purple]OpenGravity:[/bold purple]")
            console.print(Markdown(response))
