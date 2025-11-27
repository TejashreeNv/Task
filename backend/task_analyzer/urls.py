from django.urls import path, include
from tasks.views import home

urlpatterns = [
    path("", home),  # root returns JSON
    path("api/tasks/", include("tasks.urls")),  # task APIs
]
