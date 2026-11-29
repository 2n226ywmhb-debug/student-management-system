# Infrastructure as Code (IaC) Explanation

## 1. Introduction

Infrastructure as Code (IaC) is a method of managing and configuring computing infrastructure through code instead of performing every setup task manually. It allows developers to automate the process of preparing the environment required to run an application. By using scripts, developers can create folders, install dependencies, configure settings and initialise databases in a consistent and organised manner.

In this project, the Student Management System applies the concept of IaC through a Python automation script named `setup.py`. The application is developed using Python, Flask and SQLite. The setup script automates the preparation of the application environment, reducing the need for users to configure everything manually before running the system.

## 2. Benefits of Infrastructure as Code

IaC provides several benefits to software development and system management.

**Automation:** IaC reduces repetitive manual work by automating setup activities. In our project, the `setup.py` script automatically checks the Python version, creates the required folders, installs dependencies, prepares the configuration file and initialises the database.

**Consistency:** Automation ensures that the same setup procedures are followed whenever the application is prepared. This reduces differences between development environments and minimises human errors.

**Time Efficiency:** Instead of manually creating folders, installing packages and configuring the application, users can execute one Python script to perform these tasks. This saves time and makes the installation process easier.

**Maintainability:** Setup instructions and configuration procedures are maintained in a single script. If the project requires changes, developers can update the script rather than repeatedly performing manual configuration.

**Reliability:** The script includes error handling to identify setup failures. For example, it checks whether the installed Python version is at least 3.10 and stops the setup if an error occurs.

## 3. Idempotency

Idempotency refers to the ability of an operation to produce the same intended result when executed multiple times, without unnecessarily creating duplicate resources or changing an already correct configuration.

In our Student Management System, idempotency is demonstrated through the `create_folders()` function in `setup.py`. It uses `os.makedirs(folder, exist_ok=True)` to create the required folders, including `templates`, `static`, `tests` and `screenshots`. If these folders already exist, the script does not create duplicate folders or generate an error.

Another example is the `create_config()` function. It checks whether `config.py` already exists before creating it. Therefore, an existing configuration file is not overwritten during subsequent setup executions.

The `init_db()` function in `app.py` also supports idempotency by using the SQL statement `CREATE TABLE IF NOT EXISTS`. This ensures that the students table is created only when it does not already exist.

## 4. Repeatability

Repeatability means that the same setup process can be executed multiple times to prepare an application environment using the same defined instructions.

In our project, repeatability is achieved through the `main()` function in `setup.py`. It executes the setup activities in a specific sequence:

1. Checks whether the Python version is 3.10 or above.
2. Creates the required project folders.
3. Installs the necessary packages using `requirements.txt`.
4. Creates the `config.py` file if it does not exist.
5. Initialises the SQLite database.
6. Starts the Flask application.

By following these steps, developers can prepare the Student Management System using the same automated procedure instead of repeating manual installation and configuration tasks.

## 5. Version Control

Version control is a system that records changes made to project files over time. Git is used in our project to manage and track modifications to the source code and setup scripts.

The project files, including `setup.py`, `app.py`, `config.py` and `requirements.txt`, can be maintained in a GitHub repository. This allows group members to access the same project files, review changes and collaborate during development.

Version control also helps developers identify previous versions of files and restore earlier versions when necessary. If modifications are made to the setup script, Git can track those changes and maintain a record of the project's development.

## 6. Application of IaC in Our Project

The Student Management System demonstrates a practical application of IaC through its automated Python setup script. Instead of requiring users to manually prepare the environment, the script performs the necessary setup activities through predefined functions.

The `check_python()` function verifies the minimum Python version, while `create_folders()` prepares the required directories. The `install_dependencies()` function installs packages listed in `requirements.txt`, and `create_config()` prepares the application configuration. Furthermore, `setup_database()` calls the `init_db()` function from `app.py` to initialise the SQLite database.

Finally, the `start_application()` function imports the Flask application and its configuration before starting the web server.

Overall, this implementation demonstrates how automation, idempotency, repeatability and version control can improve the installation, consistency and maintainability of a software project.

## 7. Conclusion

In conclusion, Infrastructure as Code helps simplify application setup by managing configuration and environment preparation through automated scripts. Our Student Management System demonstrates these principles through its `setup.py` and `app.py` files. By automating repetitive tasks and maintaining consistent setup procedures, the project becomes easier to install, execute and maintain. The use of Git and GitHub further supports collaboration and tracking of project changes.