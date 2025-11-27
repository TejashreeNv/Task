from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TaskSerializer
from .scoring import compute_score, detect_circular_dependencies

@api_view(["GET"])
def home(request):
    return Response({"message": "Task Analyzer Backend is running!"})

@api_view(["POST"])
def analyze_tasks(request):
    tasks = request.data.get("tasks", [])
    strategy = request.data.get("strategy", "smart")

    serializer = TaskSerializer(data=tasks, many=True)
    serializer.is_valid(raise_exception=True)

    tasks = serializer.validated_data

    if detect_circular_dependencies(tasks):
        return Response({"error": "Circular dependency detected"}, status=400)

    for t in tasks:
        t["score"] = round(compute_score(t, strategy), 2)

    tasks = sorted(tasks, key=lambda x: x["score"], reverse=True)
    return Response(tasks)

@api_view(["GET"])
def suggest_tasks(request):
    sample_tasks = [
        {"title": "Fix bug", "due_date": "2025-11-30", "estimated_hours": 2, "importance": 8, "dependencies": []},
        {"title": "Write docs", "due_date": "2025-11-28", "estimated_hours": 4, "importance": 6, "dependencies": []},
        {"title": "Deploy update", "due_date": "2025-11-27", "estimated_hours": 3, "importance": 9, "dependencies": []},
    ]

    for t in sample_tasks:
        t["score"] = compute_score(t)

    sample_tasks.sort(key=lambda x: x["score"], reverse=True)
    return Response(sample_tasks[:3])
