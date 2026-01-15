import React, { useEffect, useState } from "react";
import { taskService } from "../../services";
import { useAccountContext } from "../../contexts";

type Task = {
  id: string;
  title: string;
  description: string;
};

export default function TasksPage() {
  const { accountDetails } = useAccountContext();
  const accountId = accountDetails.id;

  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");

  async function loadTasks() {
    const res = await taskService.getTasks(accountId);
    setTasks(res.data.items);   // backend returns paginated result
  }

  useEffect(() => {
    loadTasks();
  }, []);

  async function handleAdd() {
    if (!title.trim() || !description.trim()) return;

    await taskService.createTask(accountId, title, description);
    setTitle("");
    setDescription("");
    loadTasks();
  }

  async function handleEdit(task: Task) {
    const newTitle = prompt("Update title:", task.title);
    const newDescription = prompt("Update description:", task.description);

    if (!newTitle || !newDescription) return;

    await taskService.updateTask(accountId, task.id, newTitle, newDescription);
    loadTasks();
  }

  async function handleDelete(id: string) {
    await taskService.deleteTask(accountId, id);
    loadTasks();
  }

  return (
    <div style={{ padding: 40 }}>
      <h2>Tasks</h2>

      <div style={{ display: "flex", gap: 10, marginBottom: 20 }}>
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Task title..."
        />
        <input
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Task description..."
        />
        <button onClick={handleAdd}>Add</button>
      </div>

      <ul>
        {tasks.map((task) => (
          <li key={task.id}>
            <b>{task.title}</b> — {task.description}
            <br />
            <button onClick={() => handleEdit(task)}>Edit</button>
            <button onClick={() => handleDelete(task.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
