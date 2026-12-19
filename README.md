 📚 Library Management System

A terminal-based Library Management System built with Python and SQLite. Books are organized by B.Tech branch and subject.

## Features

- Add, search and delete books
- Browse books by B.Tech branch and subject
- Add and view members
- Issue books (14-day due date) and return them
- Automatic late fine (₹5 per day)
- Data saved in a local `library.db` file

## Project Structure

```
library_management/
├── main.py        # Menu and user input
├── database.py    # SQLite queries
├── subjects.py    # B.Tech branches and subjects
└── README.md


