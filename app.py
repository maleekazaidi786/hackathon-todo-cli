"""CLI application - generated from specs/cli/commands.md"""
from uuid import UUID
from datetime import datetime

import typer
from rich.console import Console

from domain.enums import TaskStatus, TaskPriority
from repositories.in_memory import InMemoryTaskRepository
from repositories.json_file import JsonFileTaskRepository
from services.task_service import TaskService
from cli.formatters import display_task, display_tasks

app = typer.Typer(help="Todo CLI - Spec-driven development")
console = Console()

# Global repository and service
repository = JsonFileTaskRepository()
service = TaskService(repository)


@app.command()
def add(
    title: str,
    description: str = typer.Option("", "--description", "-d"),
    priority: TaskPriority = typer.Option(TaskPriority.MEDIUM, "--priority", "-p"),
    due: str = typer.Option(None, "--due", help="Due date (YYYY-MM-DD)")
):
    """Create a new task"""
    due_date = None
    if due:
        try:
            due_date = datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            console.print("[red]Invalid date format. Use YYYY-MM-DD[/red]")
            raise typer.Exit(1)
    
    try:
        task = service.create_task(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date
        )
        console.print("[green]✓ Task created successfully![/green]\n")
        display_task(task)
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def list(
    status: TaskStatus = typer.Option(None, "--status", "-s"),
    priority: TaskPriority = typer.Option(None, "--priority", "-p")
):
    """List all tasks"""
    tasks = service.list_tasks(status=status, priority=priority)
    display_tasks(tasks)


@app.command()
def show(task_id: str):
    """Show detailed task information"""
    try:
        task = service.get_task(UUID(task_id))
        display_task(task)
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def update(
    task_id: str,
    title: str = typer.Option(None, "--title", "-t"),
    description: str = typer.Option(None, "--description", "-d"),
    status: TaskStatus = typer.Option(None, "--status", "-s"),
    priority: TaskPriority = typer.Option(None, "--priority", "-p")
):
    """Update a task"""
    try:
        task = service.update_task(
            task_id=UUID(task_id),
            title=title,
            description=description,
            status=status,
            priority=priority
        )
        console.print("[green]✓ Task updated successfully![/green]\n")
        display_task(task)
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def complete(task_id: str):
    """Mark a task as completed"""
    try:
        task = service.complete_task(UUID(task_id))
        console.print("[green]✓ Task completed![/green]\n")
        display_task(task)
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def delete(task_id: str):
    """Delete a task"""
    if typer.confirm(f"Are you sure you want to delete task {task_id}?"):
        try:
            if service.delete_task(UUID(task_id)):
                console.print("[green]✓ Task deleted successfully![/green]")
            else:
                console.print("[yellow]Task not found[/yellow]")
        except ValueError as e:
            console.print(f"[red]Error: {e}[/red]")
            raise typer.Exit(1)
    else:
        console.print("[dim]Cancelled[/dim]")