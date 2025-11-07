[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/uHev5Frg)
# Task Class - Midterm Project

**Course:** CS 243 - Software Development Tools  
**Assignment:** Midterm - Comprehensive Development Tools Assessment

---

## Overview

Demonstrate mastery of all core software development tools covered in Weeks 1-5 by building a Python project from scratch using proper development workflows. This comprehensive midterm assignment integrates command line skills, Git version control, collaborative development practices, and test-driven development.

---

## What You'll Need

- Python 3.10+
- Git and GitHub account
- pytest and pytest-cov installed
- VS Code or preferred code editor
- Terminal/Command line access

---

## Learning Objectives

By completing this midterm, you will demonstrate:

- Command line proficiency for project setup and management
- Git fundamentals: commits, branches, merging
- GitHub collaboration: remote repositories, pull requests
- Test-driven development workflow
- Writing comprehensive test suites with pytest
- Test coverage analysis and improvement
- Professional project documentation

---

## Project: Simple Task Class Module

You'll build a Python Task class with basic functionality. The project must demonstrate all key skills from Weeks 1-5 in a focused, manageable scope.

### Core Features Required:

1. **Task class** with title, description, and status
2. **Mark tasks as complete**
3. **Basic validation** for required fields
4. **Dictionary conversion** methods

---

## Part 1: Project Setup & Command Line (20 points)

### Requirements:

**The project structure has been created for you:**

```
task-midterm/
├── src/
│   ├── __init__.py
│   └── task.py
├── tests/
│   ├── __init__.py
│   └── test_task.py
├── .gitignore
├── requirements.txt
└── README.md
```

**Your tasks:**

1. **Create and activate virtual environment:**

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

**Note:** The `.gitignore` file is already configured to exclude `venv/`, `__pycache__/`, `*.pyc`, and `.pytest_cache/`.

**Deliverable:** Proper project structure with virtual environment setup (15 minutes)

---

## Part 2: Git Repository Setup (15 points)

### Requirements:

1. **Initialize Git repository and make initial commit:**

```bash
git init
git add .
git commit -m "Initial project structure"
```

2. **Create GitHub repository** named `task-midterm`

3. **Connect and push:**

```bash
git remote add origin [your-repo-url]
git branch -M main
git push -u origin main
```

### Commit Requirements:

- **Minimum 6 meaningful commits** throughout the project
- Use clear, descriptive commit messages

**Example commits:**

- `Initial project structure`
- `Add test for task creation`
- `Implement Task class constructor`
- `Add test for mark_complete method`
- `Implement mark_complete method`
- `Update README with documentation`

**Deliverable:** GitHub repository with proper commit history (10 minutes)

---

## Part 3: Test-Driven Development - Task Class (40 points)

### Build `src/task.py` using TDD

**Requirements for Task class:**

- Properties: `title`, `description`, `is_complete` (defaults to `False`)
- Method: `mark_complete()` - sets `is_complete` to `True`
- Method: `to_dict()` - returns task as dictionary
- Validate that title is not empty (raise `ValueError`)

### TDD Process:

1. **Write test first** in `tests/test_task.py`
2. **Run test (should fail)**
3. **Implement minimal code** to pass
4. **Commit both test and implementation**
5. **Repeat** for each feature

### Required Tests (minimum 4):

- Test task creation with valid data
- Test task creation with empty title raises ValueError
- Test mark_complete changes status
- Test to_dict returns correct format

**Example test:**

```python
import pytest
from src.task import Task

def test_create_task_with_valid_data():
    """Test creating a task with valid title and description."""
    task = Task("Write tests", "Practice TDD")
    assert task.title == "Write tests"
    assert task.description == "Practice TDD"
    assert task.is_complete == False

def test_create_task_with_empty_title():
    """Test that empty title raises ValueError."""
    with pytest.raises(ValueError):
        Task("", "Some description")
```

**Deliverable:** Working Task class with 4+ tests and TDD commit history (60 minutes)

---

## Part 4: Advanced Testing (15 points)

### Requirements:

1. **Use a fixture** for common test setup
2. **Use parametrized test** for testing multiple inputs
3. **Achieve 85%+ test coverage**

### Example Fixture:

```python
@pytest.fixture
def sample_task():
    """Create a sample task for testing."""
    return Task("Test Task", "Test Description")

def test_mark_complete(sample_task):
    """Test marking a task as complete."""
    sample_task.mark_complete()
    assert sample_task.is_complete == True
```

### Check Coverage:

```bash
pytest --cov=src --cov-report=term-missing
```

**Deliverable:** Test suite with fixture, parametrized test, and 85%+ coverage (30 minutes)

---

## Part 5: Documentation (10 points)

### Update this README.md with:

Replace the content after this section with:

```markdown
# Task Class - Midterm Project

**Student Name:** [Your name]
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
git clone [your-repo-url]
cd task-midterm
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

**Deliverable:** Complete README.md (20 minutes)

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

