from datetime import datetime

def compute_score(task, strategy="smart"):
    """
    Simple scoring function based on importance and due date urgency.
    """
    importance = task.get("importance", 1)
    due_date = task.get("due_date", str(datetime.today().date()))
    estimated_hours = task.get("estimated_hours", 1)

    days_left = max((datetime.fromisoformat(due_date) - datetime.today()).days, 0)
    urgency = 1 / (days_left + 1)

    if strategy == "smart":
        score = importance * 0.6 + urgency * 0.4
    elif strategy == "fast":
        score = 1 / (estimated_hours + 1)
    elif strategy == "impact":
        score = importance
    elif strategy == "deadline":
        score = urgency
    else:
        score = importance * 0.5 + urgency * 0.5

    return score * 10  # scale to 0-10

def detect_circular_dependencies(tasks):
    """
    Detects if any circular dependencies exist.
    """
    graph = {t["title"]: t.get("dependencies", []) for t in tasks}

    visited = set()
    stack = set()

    def visit(node):
        if node in stack:
            return True
        if node in visited:
            return False
        stack.add(node)
        visited.add(node)
        for dep in graph.get(node, []):
            if visit(dep):
                return True
        stack.remove(node)
        return False

    return any(visit(t["title"]) for t in tasks)
