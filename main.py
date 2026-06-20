import typer
import platform
from rich.console import Console
from rich.panel import Panel
from core.agent import NovaAgent
from core.executor import CommandExecutor

app = typer.Typer(help="NovaShell: AI-Powered System Automator")
console = Console()

@app.command()
def run(prompt: str):
    """
    Execute a natural language command.
    Example: novashell \"list all files larger than 100MB in current directory\"
    """
    console.print("[bold blue]NovaShell is thinking...[/bold blue]")
    
    try:
        agent = NovaAgent()
        executor = CommandExecutor()
        
        # 1. Generate command via AI
        os_type = platform.system()
        command = agent.generate_command(prompt, os_type)
        
        if command.startswith("ERROR:"):
            console.print(f"[bold red]{command}[/bold red]")
            return

        # 2. Safety Check
        is_safe, reason = executor.is_safe(command)
        if not is_safe:
            console.print(Panel(f"[bold red]Safety Blocked![/bold red]\nReason: {reason}", title="Security Alert"))
            return

        # 3. Human-in-the-loop confirmation
        console.print(Panel(f"[bold yellow]Proposed Command:[/bold yellow]\n{command}", title="Confirmation Required"))
        confirm = typer.confirm("Do you want to execute this command?")
        
        if confirm:
            console.print("[green]Executing...[/green]")
            exit_code, output = executor.execute(command)
            if exit_code == 0:
                console.print(Panel(output, title="Execution Success", border_style="green"))
            else:
                console.print(Panel(output, title="Execution Error", border_style="red"))
        else:
            console.print("[yellow]Operation cancelled by user.[/yellow]")

    except Exception as e:
        console.print(f"[bold red]Unexpected Error: {e}[/bold red]")

if __name__ == "__main__":
    app()
