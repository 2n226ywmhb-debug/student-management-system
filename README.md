# Student Management System

A simple web-based Student Management System developed using **Python,
Flask, and SQLite**. The application allows users to manage student
records through a browser.

## 1. Project Introduction

The Student Management System is designed to make basic student-record
management easier and more organised. Instead of maintaining student
details manually, users can use the web interface to add, view, search,
update, and delete student information. The application stores its
records in an SQLite database.

The project also includes an automated setup script (`setup.py`). This
script prepares the required folders, checks the Python version,
installs the required packages, creates the configuration file when it
is missing, initialises the database, and starts the Flask application.

## 2. Project Objectives

-   To provide a simple interface for managing student information.
-   To allow users to add, view, search, update, and delete student
    records.
-   To store student information in an SQLite database.
-   To reduce repetitive manual setup through an automated Python setup
    script.
-   To make the project easier to install, run, and maintain.

## 3. Technologies Used

  Technology             Purpose
  ---------------------- -----------------------------------------------
  Python 3.10 or later   Main programming language
  Flask                  Web application framework
  SQLite                 Database for storing student records
  HTML and CSS           Web page structure and styling
  Git and GitHub         Source-code version control and collaboration

## 4. Main Application Features

-   **Add student:** Save a student's name, matriculation number, email
    address, and programme.
-   **View students:** Display the student records stored in the
    database.
-   **Search students:** Search records using a student's name or
    matriculation number.
-   **Update student:** Edit an existing student's information.
-   **Delete student:** Remove a student record.
-   **Duplicate matriculation number validation:** Prevent a
    matriculation number from being entered more than once.

## 5. Project Structure

``` text
student-management-system/
├── screenshots/
├── static/
├── templates/
├── tests/
├── app.py
├── config.py
├── requirements.txt
├── setup.py
├── README.md
└── TESTING.md
```

-   `app.py` contains the Flask routes, student-record operations, and
    SQLite database initialisation.
-   `setup.py` automates the environment and application setup process.
-   `config.py` stores the local host and port settings.
-   `requirements.txt` lists the Python packages required by the
    project.
-   `templates/` contains the HTML templates, while `static/` is used
    for static files such as CSS.
-   `tests/` and `screenshots/` are provided for project testing
    materials and screenshots.

## 6. System Requirements

Before running the project, make sure the computer has:

-   Windows, macOS, or Linux.
-   Python **3.10 or later**.
-   Git, if the project is being cloned from GitHub.
-   An internet connection during the first setup so that the required
    Flask package can be installed.

The current `requirements.txt` lists Flask as the application
dependency.

## 7. Installation and Execution

### Step 1: Clone the repository

Open a terminal and run:

``` bash
git clone https://github.com/2n226ywmhb-debug/student-management-system.git
```

### Step 2: Open the project folder

``` bash
cd student-management-system
```

### Step 3: Create and activate a virtual environment (recommended)

On Windows PowerShell:

``` powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt and run:

``` cmd
.venv\Scripts\activate.bat
```

On macOS or Linux:

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 4: Run the automated setup script

With the virtual environment activated, run:

``` bash
python setup.py
```

The setup script will:

1.  Check that Python 3.10 or later is being used.
2.  Create the required project folders if they do not already exist.
3.  Install the packages listed in `requirements.txt`.
4.  Create `config.py` if it is missing.
5.  Initialise the SQLite database and create the student table if it
    does not already exist.
6.  Start the Flask application.

### Step 5: Open the application

When the server starts, open a browser and visit:

**http://127.0.0.1:5000/**

Keep the terminal running while using the application. To stop the
server, return to the terminal and press `Ctrl + C`.

## 8. Database Information

The application uses SQLite and creates a database file named
`students.db` in the project directory when the application is
initialised. The `students` table contains:

  Field         Description
  ------------- -------------------------------------
  `id`          Automatically generated primary key
  `name`        Student's name
  `matric_no`   Unique student matriculation number
  `email`       Student's email address
  `programme`   Student's programme

## 9. Notes

-   Run `python setup.py` from the project directory.
-   The setup script installs dependencies using the Python interpreter
    that runs the script. Activating the virtual environment first
    ensures that Flask is installed in that environment.
-   The database is stored locally. Keep a backup of `students.db` if
    the student records need to be preserved.
-   This project is intended for local demonstration and learning.
    Additional security and deployment configuration would be needed
    before using it in a production environment.
