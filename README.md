# Smart Task Analyzer

A web-based Task Analyzer application that helps prioritize tasks based on deadlines, estimated effort, importance, and dependencies. Built with **Django (backend)** and **HTML/CSS/JavaScript (frontend)**.

---

## Table of Contents

- [Overview](#overview)  
- [Setup Instructions](#setup-instructions)  
- [Algorithm Explanation](#algorithm-explanation)  
- [Design Decisions](#design-decisions)  
- [Time Breakdown](#time-breakdown)  
- [Unit Tests](#unit-tests)  
- [Bonus Challenges](#bonus-challenges)  
- [Future Improvements](#future-improvements)  
- [Author](#author)  

---

## Overview

The Task Analyzer helps users manage and prioritize tasks intelligently. Users can input task details such as title, due date, estimated hours, importance, and dependencies. The backend computes a **priority score** for each task based on a selected strategy:

- **Smart Balance** – balances urgency and importance  
- **Fastest Wins** – prioritizes tasks that take less time  
- **High Impact** – prioritizes highly important tasks  
- **Deadline Driven** – prioritizes tasks closer to their deadline  

The results are returned in sorted order by score to help users focus on the most important and urgent tasks first.

---

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/TejashreeNv/Task.git
cd Task

Algorithm Explanation

The priority scoring algorithm computes a score for each task based on the selected strategy. Each task considers:

Estimated hours – Tasks with fewer hours may be prioritized in Fastest Wins.

Importance (1-10) – Tasks with higher importance score higher in High Impact.

Due date – Tasks closer to their deadlines are scored higher in Deadline Driven.

Dependencies – Tasks with unresolved dependencies are temporarily lowered in priority.

Steps:

Validate tasks input and check for circular dependencies.

Calculate base scores for each factor.

Combine factors using weighted formula depending on the strategy.

Round the score and sort tasks descendingly.

This ensures a balanced prioritization, reducing workload stress while maximizing task efficiency.

Design Decisions

Framework: Django for backend API, HTML/JS for lightweight frontend

Database: SQLite (default, simple for local testing)

No authentication: Simplified as per assignment requirements

Sorting strategies: Multiple strategies give flexibility to analyze tasks differently

Frontend simplicity: Focused on functionality and readability

Time Breakdown
Task	Time Spent
Backend setup (Django API)	6 hours
Frontend (HTML/CSS/JS)	5 hours
Algorithm & scoring logic	4 hours
Unit tests	2 hours
README & documentation	1 hour
Unit Tests

Included 3 unit tests for the scoring algorithm in tasks/tests.py:

Test correct score calculation for each strategy

Test circular dependency detection

Test task sorting based on scores

Run tests:

python manage.py test

Bonus Challenges

Implemented multiple sorting strategies

Frontend visualization of task results

Future Improvements

Add user authentication for multiple users

Include persistent storage for tasks

Advanced analytics with graphs for task distribution

Deployment using Docker and cloud hosting

Mobile-friendly frontend

Author

Tejashree N V
Email: nvtejashree@gamil.com
GitHub: TejashreeNv
