
import os
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "FreelanceFlow",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000")),
    stateless_http=True
)

API_URL = os.environ.get(
    "API_URL",
    "http://127.0.0.1:5000"
)


@mcp.tool()
async def list_clients():
    """Get all clients stored in FreelanceFlow."""

    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_URL}/api/clients")
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def create_client(name: str, email: str, company: str, phone: str):
    """Create a new client in FreelanceFlow."""

    data = {
        "name": name,
        "email": email,
        "company": company,
        "phone": phone
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_URL}/api/clients",
            json=data
        )
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def list_projects():
    """Get all projects stored in FreelanceFlow."""

    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_URL}/api/projects")
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def create_project(
    client_id: int,
    title: str,
    description: str = "",
    budget: float = 0,
    deadline: str = ""
):
    """Create a new project for an existing client."""

    data = {
        "client_id": client_id,
        "title": title,
        "description": description,
        "budget": budget,
        "deadline": deadline
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_URL}/api/projects",
            json=data
        )
        response.raise_for_status()
        return response.json()

@mcp.tool()
async def list_tasks():
    """Get all tasks stored in FreelanceFlow."""

    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_URL}/api/tasks")
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def create_task(
    project_id: int,
    title: str,
    due_date: str = "",
    priority: str = "medium"
):
    """Create a new task for an existing project."""

    data = {
        "project_id": project_id,
        "title": title,
        "due_date": due_date,
        "priority": priority
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_URL}/api/tasks",
            json=data
        )
        response.raise_for_status()
        return response.json()   
@mcp.tool()
async def list_payments():
    """Get all payments stored in FreelanceFlow."""

    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_URL}/api/payments")
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def create_payment(
    project_id: int,
    amount: float,
    due_date: str = ""
):
    """Record a payment for an existing project."""

    data = {
        "project_id": project_id,
        "amount": amount,
        "due_date": due_date
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_URL}/api/payments",
            json=data
        )
        response.raise_for_status()
        return response.json()
@mcp.tool()
async def update_task_status(task_id: int, status: str):
    """Update a task status: todo, in_progress, or completed."""

    async with httpx.AsyncClient() as client:
        response = await client.patch(
            f"{API_URL}/api/tasks/{task_id}/status",
            json={"status": status}
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def update_project_status(project_id: int, status: str):
    """Update a project status: not_started, in_progress, or completed."""

    async with httpx.AsyncClient() as client:
        response = await client.patch(
            f"{API_URL}/api/projects/{project_id}/status",
            json={"status": status}
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def update_payment_status(payment_id: int, status: str):
    """Update a payment status: pending or paid."""

    async with httpx.AsyncClient() as client:
        response = await client.patch(
            f"{API_URL}/api/payments/{payment_id}/status",
            json={"status": status}
        )
        response.raise_for_status()
        return response.json()
@mcp.tool()
async def get_dashboard_summary():
    """Get FreelanceFlow dashboard statistics and payment summary."""

    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_URL}/api/dashboard")
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_upcoming_deadlines():
    """Get all upcoming project and task deadlines."""

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{API_URL}/api/upcoming-deadlines"
        )
        response.raise_for_status()
        return response.json()
    
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
