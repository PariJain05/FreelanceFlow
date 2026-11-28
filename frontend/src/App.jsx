import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [clients, setClients] = useState([]);
  const [showClientForm, setShowClientForm] = useState(false);
  const [clientName, setClientName] = useState("");
  const [clientEmail, setClientEmail] = useState("");
  const [clientCompany, setClientCompany] = useState("");
  const [clientPhone, setClientPhone] = useState("");
  const [projects, setProjects] = useState([]);
  const [showProjectForm, setShowProjectForm] = useState(false);
  const [projectTitle, setProjectTitle] = useState("");
  const [projectClient, setProjectClient] = useState("");
  const [projectDescription, setProjectDescription] = useState("");
  const [projectBudget, setProjectBudget] = useState("");
  const [projectDeadline, setProjectDeadline] = useState("");
  const [tasks, setTasks] = useState([]);
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [taskTitle, setTaskTitle] = useState("");
  const [taskProject, setTaskProject] = useState("");
  const [taskDueDate, setTaskDueDate] = useState("");
  const [taskPriority, setTaskPriority] = useState("medium");
  const [showPaymentForm, setShowPaymentForm] = useState(false);
  const [paymentProject, setPaymentProject] = useState("");
  const [paymentAmount, setPaymentAmount] = useState("");
  const [paymentDueDate, setPaymentDueDate] = useState("");
  const [payments, setPayments] = useState([]);
  const [summary, setSummary] = useState({});
  const [deadlines, setDeadlines] = useState([]);

  useEffect(() => {
    fetch("https://freelanceflow-backend-bsf6.onrender.com/api/clients")
      .then((res) => res.json())
      .then(setClients);

    fetch("https://freelanceflow-backend-bsf6.onrender.com/api/projects")
      .then((res) => res.json())
      .then(setProjects);

    fetch("https://freelanceflow-backend-bsf6.onrender.com/api/tasks")
      .then((res) => res.json())
      .then(setTasks);

    fetch("https://freelanceflow-backend-bsf6.onrender.com/api/payments")
      .then((res) => res.json())
      .then(setPayments);

    fetch("https://freelanceflow-backend-bsf6.onrender.com/api/dashboard")
      .then((res) => res.json())
      .then(setSummary);

    fetch(
      "https://freelanceflow-backend-bsf6.onrender.com/api/upcoming-deadlines",
    )
      .then((res) => res.json())
      .then(setDeadlines);
  }, []);

  const handleAddClient = async (e) => {
    e.preventDefault();

    const response = await fetch(
      "https://freelanceflow-backend-bsf6.onrender.com/api/clients",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: clientName,
          email: clientEmail,
          company: clientCompany,
          phone: clientPhone,
        }),
      },
    );

    if (response.ok) {
      const updatedClients = await fetch(
        "https://freelanceflow-backend-bsf6.onrender.com/api/clients",
      );
      setClients(await updatedClients.json());

      setClientName("");
      setClientEmail("");
      setClientCompany("");
      setClientPhone("");
      setShowClientForm(false);

      alert("Client added successfully!");
    } else {
      alert("Could not add client. Please check the details.");
    }
  };
  const handleAddProject = async (e) => {
    e.preventDefault();

    const response = await fetch(
      "https://freelanceflow-backend-bsf6.onrender.com/api/projects",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          client_id: projectClient,
          title: projectTitle,
          description: projectDescription,
          budget: Number(projectBudget),
          deadline: projectDeadline,
        }),
      },
    );

    if (response.ok) {
      const updatedProjects = await fetch(
        "https://freelanceflow-backend-bsf6.onrender.com/api/projects",
      );
      setProjects(await updatedProjects.json());

      setProjectTitle("");
      setProjectClient("");
      setProjectDescription("");
      setProjectBudget("");
      setProjectDeadline("");
      setShowProjectForm(false);

      alert("Project added successfully!");
    } else {
      alert("Could not add project. Please check the details.");
    }
  };
  const handleAddTask = async (e) => {
    e.preventDefault();

    const response = await fetch(
      "https://freelanceflow-backend-bsf6.onrender.com/api/tasks",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          project_id: taskProject,
          title: taskTitle,
          due_date: taskDueDate,
          priority: taskPriority,
        }),
      },
    );

    if (response.ok) {
      const updatedTasks = await fetch(
        "https://freelanceflow-backend-bsf6.onrender.com/api/tasks",
      );
      setTasks(await updatedTasks.json());

      setTaskTitle("");
      setTaskProject("");
      setTaskDueDate("");
      setTaskPriority("medium");
      setShowTaskForm(false);

      alert("Task added successfully!");
    } else {
      alert("Could not add task. Please check the details.");
    }
  };

  const handleAddPayment = async (e) => {
    e.preventDefault();

    const response = await fetch(
      "https://freelanceflow-backend-bsf6.onrender.com/api/payments",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          project_id: Number(paymentProject),
          amount: Number(paymentAmount),
          due_date: paymentDueDate,
        }),
      },
    );

    if (response.ok) {
      const paymentsResponse = await fetch(
        "https://freelanceflow-backend-bsf6.onrender.com/api/payments",
      );
      setPayments(await paymentsResponse.json());

      setPaymentProject("");
      setPaymentAmount("");
      setPaymentDueDate("");
      setShowPaymentForm(false);

      alert("Payment added successfully!");
    } else {
      alert("Failed to add payment.");
    }
  };

  return (
    <div className="layout">
      <aside className="sidebar">
        <h2>FreelanceFlow</h2>
        <p className="sidebar-subtitle">Business Manager</p>

        <nav>
          <a href="#dashboard">Dashboard</a>
          <a href="#deadlines">Deadlines</a>
          <a href="#clients">Clients</a>
          <a href="#projects">Projects</a>
          <a href="#tasks">Tasks</a>
          <a href="#payments">Payments</a>
        </nav>
      </aside>

      <main className="main-content">
        <header className="page-header">
          <h1>Welcome to FreelanceFlow</h1>
          <p>Manage your freelance business in one place.</p>
        </header>

        <section id="dashboard">
          <h2>Dashboard Overview</h2>

          <div className="summary-grid">
            <div className="summary-card">
              <h3>Total Clients</h3>
              <p>{summary.total_clients}</p>
            </div>

            <div className="summary-card">
              <h3>Total Projects</h3>
              <p>{summary.total_projects}</p>
            </div>

            <div className="summary-card">
              <h3>Total Tasks</h3>
              <p>{summary.total_tasks}</p>
            </div>

            <div className="summary-card">
              <h3>Total Payments</h3>
              <p>{summary.total_payments}</p>
            </div>

            <div className="summary-card">
              <h3>Paid Amount</h3>
              <p>₹{summary.paid_amount}</p>
            </div>

            <div className="summary-card">
              <h3>Pending Amount</h3>
              <p>₹{summary.pending_amount}</p>
            </div>
          </div>
        </section>

        <section id="deadlines">
          <h2>Upcoming Deadlines</h2>
          {deadlines.map((deadline, index) => (
            <div className="data-card" key={index}>
              <h3>{deadline.task_title}</h3>
              <p>Project: {deadline.project_title}</p>
              <p>Due Date: {deadline.due_date}</p>
              <p>Status: {deadline.status}</p>
            </div>
          ))}
        </section>

        <section id="clients">
          <h2>My Clients</h2>

          <button onClick={() => setShowClientForm(!showClientForm)}>
            {showClientForm ? "Cancel" : "+ Add New Client"}
          </button>

          {showClientForm && (
            <form onSubmit={handleAddClient} className="client-form">
              <input
                type="text"
                placeholder="Client Name"
                value={clientName}
                onChange={(e) => setClientName(e.target.value)}
                required
              />

              <input
                type="email"
                placeholder="Email Address"
                value={clientEmail}
                onChange={(e) => setClientEmail(e.target.value)}
              />

              <input
                type="text"
                placeholder="Company Name"
                value={clientCompany}
                onChange={(e) => setClientCompany(e.target.value)}
              />

              <input
                type="text"
                placeholder="Phone Number"
                value={clientPhone}
                onChange={(e) => setClientPhone(e.target.value)}
              />

              <button type="submit">Save Client</button>
            </form>
          )}
          {clients.map((client) => (
            <div className="data-card" key={client.id}>
              <h3>{client.name}</h3>
              <p>{client.email}</p>
              <p>{client.company}</p>
            </div>
          ))}
        </section>

        <section id="projects">
          <h2>My Projects</h2>

          <button onClick={() => setShowProjectForm(!showProjectForm)}>
            {showProjectForm ? "Cancel" : "+ Add New Project"}
          </button>

          {showProjectForm && (
            <form onSubmit={handleAddProject} className="client-form">
              <input
                type="text"
                placeholder="Project Title"
                value={projectTitle}
                onChange={(e) => setProjectTitle(e.target.value)}
                required
              />

              <select
                value={projectClient}
                onChange={(e) => setProjectClient(e.target.value)}
                required
              >
                <option value="">Select Client</option>
                {clients.map((client) => (
                  <option key={client.id} value={client.id}>
                    {client.name}
                  </option>
                ))}
              </select>

              <input
                type="text"
                placeholder="Project Description"
                value={projectDescription}
                onChange={(e) => setProjectDescription(e.target.value)}
              />

              <input
                type="number"
                placeholder="Budget (₹)"
                value={projectBudget}
                onChange={(e) => setProjectBudget(e.target.value)}
                required
              />

              <label>Project Deadline</label>
              <input
                type="date"
                value={projectDeadline}
                onChange={(e) => setProjectDeadline(e.target.value)}
              />

              <button type="submit">Save Project</button>
            </form>
          )}
          {projects.map((project) => (
            <div className="data-card" key={project.id}>
              <h3>{project.title}</h3>
              <p>Client: {project.client_name}</p>
              <p>Budget: ₹{project.budget}</p>
              <p>Deadline: {project.deadline}</p>
              <p>Status: {project.status}</p>
              <select
                value={project.status}
                onChange={async (e) => {
                  await fetch(
                    `https://freelanceflow-backend-bsf6.onrender.com/api/projects/${project.id}/status`,
                    {
                      method: "PATCH",
                      headers: {
                        "Content-Type": "application/json",
                      },
                      body: JSON.stringify({ status: e.target.value }),
                    },
                  );

                  const response = await fetch(
                    "https://freelanceflow-backend-bsf6.onrender.com/api/projects",
                  );
                  setProjects(await response.json());
                }}
              >
                <option value="not_started">Not Started</option>
                <option value="in_progress">In Progress</option>
                <option value="completed">Completed</option>
              </select>
            </div>
          ))}
        </section>

        <section id="tasks">
          <h2>My Tasks</h2>

          <button onClick={() => setShowTaskForm(!showTaskForm)}>
            {showTaskForm ? "Cancel" : "+ Add New Task"}
          </button>

          {showTaskForm && (
            <form onSubmit={handleAddTask} className="client-form">
              <input
                type="text"
                placeholder="Task Title"
                value={taskTitle}
                onChange={(e) => setTaskTitle(e.target.value)}
                required
              />

              <select
                value={taskProject}
                onChange={(e) => setTaskProject(e.target.value)}
                required
              >
                <option value="">Select Project</option>
                {projects.map((project) => (
                  <option key={project.id} value={project.id}>
                    {project.title}
                  </option>
                ))}
              </select>

              <label>Task Due Date</label>
              <input
                type="date"
                value={taskDueDate}
                onChange={(e) => setTaskDueDate(e.target.value)}
              />

              <select
                value={taskPriority}
                onChange={(e) => setTaskPriority(e.target.value)}
              >
                <option value="low">Low Priority</option>
                <option value="medium">Medium Priority</option>
                <option value="high">High Priority</option>
              </select>

              <button type="submit">Save Task</button>
            </form>
          )}
          {tasks.map((task) => (
            <div className="data-card" key={task.id}>
              <h3>{task.title}</h3>
              <p>Project: {task.project_title}</p>
              <p>Due Date: {task.due_date}</p>
              <p>Priority: {task.priority}</p>
              <p>Status: {task.status}</p>

              <select
                value={task.status}
                onChange={async (e) => {
                  await fetch(
                    `https://freelanceflow-backend-bsf6.onrender.com/api/tasks/${task.id}/status`,
                    {
                      method: "PATCH",
                      headers: {
                        "Content-Type": "application/json",
                      },
                      body: JSON.stringify({ status: e.target.value }),
                    },
                  );

                  const response = await fetch(
                    "https://freelanceflow-backend-bsf6.onrender.com/api/tasks",
                  );
                  setTasks(await response.json());
                }}
              >
                <option value="todo">To Do</option>
                <option value="in_progress">In Progress</option>
                <option value="completed">Completed</option>
              </select>
            </div>
          ))}
        </section>

        <section id="payments">
          <h2>My Payments</h2>
          <button onClick={() => setShowPaymentForm(!showPaymentForm)}>
            + Add New Payment
          </button>

          {showPaymentForm && (
            <form className="client-form" onSubmit={handleAddPayment}>
              <h3>Add Payment</h3>

              <select
                value={paymentProject}
                onChange={(e) => setPaymentProject(e.target.value)}
                required
              >
                <option value="">Select Project</option>
                {projects.map((project) => (
                  <option key={project.id} value={project.id}>
                    {project.title}
                  </option>
                ))}
              </select>

              <input
                type="number"
                placeholder="Payment Amount"
                value={paymentAmount}
                onChange={(e) => setPaymentAmount(e.target.value)}
                required
              />

              <input
                type="date"
                value={paymentDueDate}
                onChange={(e) => setPaymentDueDate(e.target.value)}
                required
              />

              <button type="submit">Save Payment</button>
            </form>
          )}
          {payments.map((payment) => (
            <div className="data-card" key={payment.id}>
              <h3>₹{payment.amount}</h3>
              <p>Project: {payment.project_title}</p>
              <p>Due Date: {payment.due_date}</p>
              <p>Status: {payment.status}</p>
              <select
                value={payment.status}
                onChange={async (e) => {
                  await fetch(
                    `https://freelanceflow-backend-bsf6.onrender.com/api/payments/${payment.id}/status`,
                    {
                      method: "PATCH",
                      headers: {
                        "Content-Type": "application/json",
                      },
                      body: JSON.stringify({ status: e.target.value }),
                    },
                  );

                  const response = await fetch(
                    "https://freelanceflow-backend-bsf6.onrender.com/api/payments",
                  );
                  setPayments(await response.json());
                  const dashboardResponse = await fetch(
                    "https://freelanceflow-backend-bsf6.onrender.com/api/dashboard",
                  );
                  setSummary(await dashboardResponse.json());
                }}
              >
                <option value="pending">Pending</option>
                <option value="paid">Paid</option>
              </select>
            </div>
          ))}
        </section>
      </main>
    </div>
  );
}

export default App;
