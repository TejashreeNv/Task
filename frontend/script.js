function getTasksFromInputs() {
    const title = document.getElementById("title").value;
    const due_date = document.getElementById("due_date").value;
    const hours = parseFloat(document.getElementById("hours").value);
    const importance = parseFloat(document.getElementById("importance").value);
    const dependencies = document.getElementById("dependencies").value.split(",").map(d => d.trim()).filter(Boolean);

    return { title, due_date, estimated_hours: hours, importance, dependencies };
}

let tasks = [];

function addTask() {
    const task = getTasksFromInputs();
    tasks.push(task);
    document.getElementById("results").innerHTML = `<pre>${JSON.stringify(tasks, null, 2)}</pre>`;
}

async function analyzeTasks() {
    const strategy = document.getElementById("strategy").value;

    const response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tasks, strategy })
    });

    const data = await response.json();

    document.getElementById("results").innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
}
