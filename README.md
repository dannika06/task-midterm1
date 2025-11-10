```markdown
# Task Class - Midterm Project

**Student Name:** Dannika Covarrubias
**Course:** CS 243 - Software Development Tools

## Project Description
A simple Task class built using Test-Driven Development to demonstrate command line, Git, and testing skills.

## Features
- Create tasks with title and description
- Mark tasks as complete
- Convert tasks to dictionary format
- Input validation

## Installation
```bash
git clone https://github.com/dannika06/task-midterm1.git
cd task-midterm1
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running Tests
```bash
pytest
pytest --cov=src  # with coverage
```

## Example Usage
```python
from src.task import Task

# Create a task
task = Task("Learn TDD", "Practice test-driven development")

# Mark it complete
task.mark_complete()

# Convert to dictionary
task_dict = task.to_dict()
```

## What I Learned
[1 paragraph reflecting on skills from Weeks 1-5]
```
Between Weeks 1 and 5 I learned about GitHub, how to use it and why it is useful. I learned about the command line and why it can be useful and how to actually use it. This was really interesting because I have never learned about the command line before and what its purpose was. In GitHub I learned how to use it with other people and how to request pushes and merges which will be very useful in the future. I also learned how to write test functions and about TDD where you write tests firsts and then write minimal code to fix any errors. I find this to be very useful because you are able to plan out what you want your project to do and then make little changes to reach that goal. I controls how much code you actually write at once. 
```
---

## Submission Instructions

### What to Submit on Canvas:

1. **repository-link.txt** containing:
    - Your GitHub repository URL
    - Your name

2. **coverage-report.txt** containing:
    - Output from `pytest --cov=src --cov-report=term-missing`

3. **commit-history.txt** containing:
    - Output from `git log --oneline`

---

## Grading Rubric

### Part 1: Project Setup & Command Line (20 points)

- Correct directory structure: 8 pts
- Virtual environment configured: 6 pts
- Dependencies and .gitignore configured: 6 pts

### Part 2: Git Repository Setup (15 points)

- Repository initialized and pushed: 8 pts
- Minimum 6 meaningful commits with clear messages: 7 pts

### Part 3: Task Class TDD (40 points)

- Task class functionality correct: 20 pts
- Minimum 4 tests covering requirements: 12 pts
- TDD process visible in commits: 8 pts

### Part 4: Advanced Testing (15 points)

- Fixture used appropriately: 5 pts
- Parametrized test implemented: 5 pts
- Test coverage 85%+: 5 pts

### Part 5: Documentation (10 points)

- README.md complete and clear: 10 pts

**Total: 100 points**

**Deductions:**

- Not following TDD (tests written at end): -20 pts
- Poor commit messages: -5 pts
- Tests don't pass: -15 pts
- venv included in repository: -5 pts
- No .gitignore: -5 pts

---

## Getting Started

1. Accept the GitHub Classroom assignment
2. Clone your repository
3. Set up your virtual environment
4. Start with Part 1 and work through each part sequentially
5. Follow the TDD process for Part 3
6. Commit frequently with clear messages
7. Submit the required files on Canvas

Good luck!

