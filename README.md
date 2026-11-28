# FreelanceFlow – Freelancer Project & Client Management Platform

FreelanceFlow is a freelancer management platform that helps freelancers manage clients, projects, tasks, payments, and upcoming deadlines in one place.

It includes a web-based dashboard and an MCP server that allows AI assistants such as Claude to interact with the application and perform real operations using natural language.

## Live Application

- **Frontend:** https://freelance-flow-orcin.vercel.app
- **Backend API:** https://freelanceflow-backend-bsf6.onrender.com
- **MCP Endpoint:** https://freelanceflow-mcp.onrender.com/mcp
- **GitHub Repository:** https://github.com/PariJain05/FreelanceFlow

No login is currently required to access the application.

## Features

- Client management – Create and view client records.
- Project management – Create projects and update project statuses.
- Task management – Create tasks, assign priorities, and update task statuses.
- Payment management – Track payments and their statuses.
- Dashboard – View an overview of clients, projects, tasks, and payments.
- Upcoming deadlines – Retrieve tasks and projects with approaching deadlines.
- Claude integration – Manage application data through natural-language instructions using MCP.

## Technology Stack

| Component               | Technology                   |
| ----------------------- | ---------------------------- |
| Frontend                | React, Vite, JavaScript      |
| Backend                 | Python, Flask                |
| Database                | Neon PostgreSQL              |
| Database Driver         | Psycopg                      |
| AI Integration          | Model Context Protocol (MCP) |
| MCP Framework           | Python MCP SDK               |
| Version Control         | Git, GitHub                  |
| Frontend Hosting        | Vercel                       |
| Backend and MCP Hosting | Render                       |

## Architecture

The application follows a three-layer architecture:

1. **Frontend:** React application hosted on Vercel.
2. **Backend:** Flask REST API hosted on Render. It handles business logic and database operations.
3. **Database:** Neon PostgreSQL stores clients, projects, tasks, and payments.

The MCP server is separately hosted on Render. Claude connects to the MCP server, which calls the Flask API to perform operations on the database.

Claude acts as the external AI assistant. No AI model or AI API key is embedded in the application.

## MCP Tools

FreelanceFlow exposes 13 MCP tools:

| Category       | Tools                                                      |
| -------------- | ---------------------------------------------------------- |
| Clients        | `list_clients`, `create_client`                            |
| Projects       | `list_projects`, `create_project`                          |
| Tasks          | `list_tasks`, `create_task`, `update_task_status`          |
| Payments       | `list_payments`, `create_payment`, `update_payment_status` |
| Project Status | `update_project_status`                                    |
| Dashboard      | `get_dashboard_summary`                                    |
| Deadlines      | `get_upcoming_deadlines`                                   |

These tools allow Claude to retrieve and modify real application data.

## Connecting Claude Desktop

Add the following MCP server configuration to your Claude Desktop configuration file:

```json
{
  "mcpServers": {
    "freelanceflow": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://freelanceflow-mcp.onrender.com/mcp"]
    }
  }
}
```

Save the configuration and restart Claude Desktop.

You can then ask Claude to:

- List all clients.
- Create a new project.
- Create a task for an existing project.
- Update a task status.
- Update a payment status.
- Show the dashboard summary.
- Find upcoming deadlines.

## Local Development Setup

### Prerequisites

- Python
- Node.js and npm
- Git
- A PostgreSQL database

### 1. Clone the repository

```bash
git clone https://github.com/PariJain05/FreelanceFlow.git
cd FreelanceFlow
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the backend folder and configure:

```env
DATABASE_URL=your_postgresql_connection_string
```

Start the backend:

```bash
python app.py
```

### 3. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

### 4. Set up the MCP server

Open another terminal:

```bash
cd mcp_server
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the backend URL in the MCP server environment:

```env
API_URL=http://127.0.0.1:5000
```

Start the MCP server:

```bash
python server.py
```

The local MCP endpoint is:

`http://localhost:8000/mcp`

## Security Notes

- Database credentials are stored in environment variables.
- Environment files are excluded from Git using `.gitignore`.
- Database credentials and secrets should never be committed to GitHub.
- The current application does not implement user authentication.

## Future Enhancements

- User authentication and authorization.
- Advanced project analytics.
- Invoice generation and downloadable reports.
- Email and payment notifications.
- Improved role-based access control.

---

**FreelanceFlow** – Simplifying freelancer operations through web technology and AI-assisted workflows.
