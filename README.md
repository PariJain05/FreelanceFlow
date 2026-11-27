# FreelanceFlow

FreelanceFlow is a freelancer management application that helps freelancers manage clients, projects, tasks, payments, and upcoming deadlines.

It also provides an MCP server that allows Claude Desktop to interact with the application through tools, without integrating an AI model into the application itself.

## Tech Stack

- **Frontend:** React, Vite
- **Backend:** Python, Flask
- **Database:** SQLite
- **MCP:** Python MCP SDK
- **API Communication:** REST API, HTTPX

## Features

- Manage clients and their contact details
- Create and track projects
- Add and manage tasks
- Track payments and payment status
- View dashboard summaries
- Monitor upcoming deadlines
- Update project, task, and payment statuses
- Manage application data through Claude using MCP tools

## Project Structure

```text
FreelanceFlow/
├── backend/
│   ├── app.py
│   ├── database.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── package.json
│   └── ...
├── mcp_server/
│   ├── server.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Running the Application Locally

### 1. Backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows:**

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies and start the server:

```bash
pip install -r requirements.txt
python app.py
```

Backend runs at:

`http://127.0.0.1:5000`

### 2. Frontend

Open a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

### 3. MCP Server

Open another terminal:

```bash
cd mcp_server
python -m venv venv
```

Activate and install dependencies:

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Start the MCP server:

```bash
python server.py
```

The MCP server uses the local Flask API at `http://127.0.0.1:5000`.

## Claude Desktop Integration

Add the following configuration to your Claude Desktop configuration file, replacing the paths with the actual paths on your computer:

```json
{
  "mcpServers": {
    "freelanceflow": {
      "command": "FULL_PATH_TO_FREELANCEFLOW\\mcp_server\\venv\\Scripts\\python.exe",
      "args": ["FULL_PATH_TO_FREELANCEFLOW\\mcp_server\\server.py"]
    }
  }
}
```

Restart Claude Desktop after saving the configuration.

## Architecture

The application has two ways to interact with its data:

1. **Web Interface:** Users interact with the React frontend, which communicates with the Flask REST API.
2. **Claude Integration:** Claude Desktop connects to the MCP server, which calls the same Flask REST API to perform operations.

Both interfaces use the same backend and SQLite database.

## Project Goal

Build a business management application that can be operated through both a traditional web interface and Claude using MCP, without embedding an AI model inside the application.
