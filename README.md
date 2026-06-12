# Leap Year Checker

![CI](https://github.com/YOUR_USERNAME/leap-year-checker/actions/workflows/ci.yml/badge.svg)

## Overview

Leap Year Checker is a simple Python application that determines whether a given year is a leap year based on standard calendar rules.

This project demonstrates:

- Python programming
- Unit testing with pytest
- Code linting with flake8
- Test coverage reporting
- Continuous Integration using GitHub Actions

---

## Project Structure

```text
leap-year-checker/
│
├── leapyear.py
├── test.py
├── requirements.txt
├── README.md
│
└── .github/
    └── workflows/
        └── ci.yml
```

---

## Leap Year Rules

A year is a leap year if:

- It is divisible by 400, OR
- It is divisible by 4 but not divisible by 100

Examples:

| Year | Result |
|------|---------|
| 2000 | Leap Year |
| 1900 | Not Leap Year |
| 2024 | Leap Year |
| 2023 | Not Leap Year |

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/leap-year-checker.git
```

Move into the project directory:

```bash
cd leap-year-checker
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python leapyear.py
```

Example:

```text
Enter a year: 2024
2024 is a Leap Year
```

---

## Run Unit Tests

```bash
pytest test.py
```

---

## Run Coverage Report

```bash
pytest --cov=leapyear test.py
```

---

## Run Linting

```bash
flake8 .
```

---

## GitHub Actions Workflow

The CI pipeline automatically runs on every:

- Push to main
- Pull Request to main

Pipeline stages:

1. Install dependencies
2. Run flake8 linting
3. Run pytest unit tests
4. Generate coverage report

---

## Technologies Used

- Python
- Pytest
- Pytest-Cov
- Flake8
- GitHub Actions

---

## Author

Shruti Chaurasiya