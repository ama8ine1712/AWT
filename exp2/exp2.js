const express = require("express");
const app = express();

app.use(express.urlencoded({ extended: true }));
app.use(express.json());

// middleware
app.use((req, res, next) => {
  console.log(req.method, req.url);
  next();
});

let tasks = [];

app.get("/", (req, res) => {
  res.sendFile(__dirname + "/index.html");
});

app.post("/add-task", (req, res) => {
  const { title, description } = req.body;

  if (!title || !description) {
    return res.send("All fields are required");
  }

  const task = {
    id: tasks.length + 1,
    title,
    description,
    status: "Pending"
  };

  tasks.push(task);

  res.send(`
    <h2>Task Added Successfully</h2>
    <p><b>Title:</b> ${title}</p>
    <p><b>Description:</b> ${description}</p>
    <p><b>Status:</b> Pending</p>
    <a href="/">Go Back</a>
  `);
});

app.get("/tasks", (req, res) => {
  res.json(tasks);
});

app.post("/complete-task", (req, res) => {
  const { id } = req.body;

  const task = tasks.find(t => t.id == id);

  if (!task) {
    return res.send("Task not found");
  }

  task.status = "Completed";
  res.send(`Task ${id} marked as Completed <br><a href="/">Go Back</a>`);
});

app.listen(3000, () => {
  console.log("Server running on port 3000");
});
