from django.test import TestCase
from .scoring import compute_score, detect_circular_dependencies
import datetime

class ScoringTests(TestCase):
    def test_past_due_increases_score(self):
        task = {
            "title": "Test",
            "due_date": datetime.date.today() - datetime.timedelta(days=1),
            "estimated_hours": 2,
            "importance": 5,
            "dependencies": []
        }
        score = compute_score(task)
        self.assertTrue(score > 10)

    def test_circular_dependencies(self):
        tasks = [
            {"title": "A", "dependencies": ["B"]},
            {"title": "B", "dependencies": ["A"]},
        ]
        self.assertTrue(detect_circular_dependencies(tasks))

    def test_scoring_strategy_fast(self):
        task = {
            "title": "Quick",
            "due_date": datetime.date.today(),
            "estimated_hours": 1,
            "importance": 5,
            "dependencies": []
        }
        score = compute_score(task, strategy="fast")
        self.assertTrue(score > 10)
