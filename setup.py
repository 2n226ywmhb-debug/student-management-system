import sys
import subprocess
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)


# Check Python version
def check_python():
    print("Checking Python environment...")

    if sys.version_info < (3, 10):
        raise RuntimeError("Python 3.10 or above is required.")

    print("Python environment is ready.")


# Create required folders
def create_folders():
    folders = ["templates", "static", "tests", "screenshots"]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    print("Required folders are ready.")


# Install dependencies
def install_dependencies():
    print("Installing dependencies...")

    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
        check=True
    )

    print("Dependencies installed successfully.")


# Create configuration file
def create_config():
    config = Path("config.py")

    if not config.exists():
        config.write_text(
            'HOST = "127.0.0.1"\nPORT = 5000\n',
            encoding="utf-8"
        )

    print("Configuration file is ready.")


# Initialise database
def setup_database():
    from app import init_db

    init_db()
    print("Database initialised successfully.")


# Start application
def start_application():
    from app import app
    from config import HOST, PORT

    print("Starting Student Management System...")
    app.run(host=HOST, port=PORT)


# Main setup process

def main():
    print("Starting automated setup...")

    try:
        check_python()
        create_folders()
        install_dependencies()
        create_config()
        setup_database()

        print("Setup completed successfully!")

        if os.environ.get("CI") == "true":
            print("CI environment detected. Skipping application startup.")
        else:
            start_application()

    except KeyboardInterrupt:
        print("Application stopped.")

    except Exception as error:
        print("Setup failed:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
