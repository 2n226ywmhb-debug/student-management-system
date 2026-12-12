
import pytest
import app as student_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test_students.db"
    monkeypatch.setattr(student_app, "DATABASE", test_db)

    student_app.app.config["TESTING"] = True
    student_app.init_db()

    with student_app.app.test_client() as client:
        yield client


def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_student(client):
    response = client.post("/add", data={
        "name": "Test Student",
        "matric_no": "TEST001",
        "email": "test@example.com",
        "programme": "Nursing"
    })

    assert response.status_code == 302

    with student_app.get_db_connection() as conn:
        student = conn.execute(
            "SELECT * FROM students WHERE matric_no = ?",
            ("TEST001",)
        ).fetchone()

    assert student is not None
    assert student["name"] == "Test Student"


def test_duplicate_matric_number(client):
    student_data = {
        "name": "Test Student",
        "matric_no": "TEST002",
        "email": "test@example.com",
        "programme": "Nursing"
    }

    client.post("/add", data=student_data)
    response = client.post("/add", data=student_data)

    assert response.status_code == 400
    assert b"Matric number already exists." in response.data


def test_empty_student_details(client):
    response = client.post("/add", data={
        "name": "",
        "matric_no": "",
        "email": "",
        "programme": ""
    })

    assert response.status_code == 400
    assert b"Please fill in all fields." in response.data
