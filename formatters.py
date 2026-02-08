"""Rich formatters for beautiful CLI output - generated from specs/cli/commands.md"""
from rich.console import Console
from rich.table import Table

from domain.models import Task
from domain.enums import TaskStatus, TaskPriority

console = Console()


def get_status_color(status: TaskStatus) -> str:
    """Get color for status"""
    colors = {
        TaskStatus.PENDING: "yellow",
        TaskStatus.IN_PROGRESS: "blue",
        TaskStatus.COMPLETED: "green"
    }
    return colors.get(status, "white")


def get_priority_color(priority: TaskPriority) -> str:
    """Get color for priority"""
    colors = {
        TaskPriority.LOW: "dim",
        TaskPriority.MEDIUM: "white",
        TaskPriority.HIGH: "red"
    }
    return colors.get(priority, "white")


def display_task(task: Task):
    """Display single task in detail"""
    table = Table(show_header=False, box=None)
    table.add_column("Field", style="bold cyan")
    table.add_column("Value")
    
    table.add_row("ID", str(task.id))
    table.add_row("Title", task.title)
    table.add_row("Description", task.description or "(none)")
    table.add_row("Status", f"[{get_status_color(task.status)}]{task.status.value}[/]")
    table.add_row("Priority", f"[{get_priority_color(task.priority)}]{task.priority.value}[/]")
    table.add_row("Created", task.created_at.strftime("%Y-%m-%d %H:%M"))
    table.add_row("Updated", task.updated_at.strftime("%Y-%m-%d %H:%M"))
    if task.due_date:
        table.add_row("Due Date", task.due_date.strftime("%Y-%m-%d"))
    
    console.print(table)


def display_tasks(tasks: list[Task]):
    """Display multiple tasks in a table"""
    if not tasks:
        console.print("[yellow]No tasks found[/yellow]")
        return
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=36)
    table.add_column("Title", style="bold")
    table.add_column("Status", justify="center")
    table.add_column("Priority", justify="center")
    table.add_column("Created", style="dim")
    
    for task in tasks:
        status_styled = f"[{get_status_color(task.status)}]{task.status.value}[/]"
        priority_styled = f"[{get_priority_color(task.priority)}]{task.priority.value}[/]"
        
        table.add_row(
            str(task.id),
            task.title[:50] + "..." if len(task.title) > 50 else task.title,
            status_styled,
            priority_styled,
            task.created_at.strftime("%Y-%m-%d %H:%M")
        )
    
    console.print(table)
    console.print(f"\n[dim]Total: {len(tasks)} tasks[/dim]")