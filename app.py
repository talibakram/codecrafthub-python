"""
CodeCraftHub - Course Tracking REST API

This Flask application provides CRUD operations for courses and stores
course data in a local JSON file called courses.json.

Run the application with:

    python app.py
"""

from datetime import datetime
import json
import re
from pathlib import Path

from flask import Flask, jsonify, request


# Create the Flask application
app = Flask(__name__)


# Store courses.json in the same directory as this Python file
DATA_FILE = Path(__file__).parent / "courses.json"


# Allowed values for a course's status
VALID_STATUSES = {
    "Not Started",
    "In Progress",
    "Completed",
}


# Required fields when creating or replacing a course
REQUIRED_FIELDS = {
    "name",
    "description",
    "target_date",
    "status",
}


class DataFileError(Exception):
    """Raised when the courses.json file cannot be read or written."""


def ensure_data_file():
    """
    Create courses.json automatically if it does not already exist.

    The file starts with an empty JSON list because courses are stored
    as a list of objects.
    """
    try:
        if not DATA_FILE.exists():
            DATA_FILE.write_text("[]", encoding="utf-8")
    except OSError as error:
        raise DataFileError(
            f"Could not create data file: {error}"
        ) from error


def load_courses():
    """
    Read and return all courses from courses.json.

    Returns:
        list: A list of course dictionaries.

    Raises:
        DataFileError: If the file cannot be read or contains invalid JSON.
    """
    ensure_data_file()

    try:
        file_contents = DATA_FILE.read_text(encoding="utf-8")

        # An empty file is treated as an empty list
        if not file_contents.strip():
            return []

        courses = json.loads(file_contents)

        # Make sure the JSON contains a list
        if not isinstance(courses, list):
            raise DataFileError(
                "courses.json must contain a JSON list."
            )

        return courses

    except json.JSONDecodeError as error:
        raise DataFileError(
            f"courses.json contains invalid JSON: {error}"
        ) from error
    except OSError as error:
        raise DataFileError(
            f"Could not read courses.json: {error}"
        ) from error


def save_courses(courses):
    """
    Save the list of courses to courses.json.

    Args:
        courses: List of course dictionaries.

    Raises:
        DataFileError: If the file cannot be written.
    """
    try:
        DATA_FILE.write_text(
            json.dumps(courses, indent=4),
            encoding="utf-8",
        )
    except OSError as error:
        raise DataFileError(
            f"Could not write to courses.json: {error}"
        ) from error


def get_next_course_id(courses):
    """
    Generate the next course ID.

    IDs start at 1. The next ID is one greater than the highest
    existing ID. If there are no courses, the next ID is 1.
    """
    if not courses:
        return 1

    existing_ids = [
        course["id"]
        for course in courses
        if isinstance(course.get("id"), int)
    ]

    if not existing_ids:
        return 1

    return max(existing_ids) + 1


def validate_course_data(data, require_all_fields=True):
    """
    Validate incoming course data.

    Args:
        data: Dictionary received from the request body.
        require_all_fields: If True, all course fields are required.

    Returns:
        A string containing an error message, or None if valid.
    """
    if not isinstance(data, dict):
        return "Request body must be a JSON object."

    if require_all_fields:
        missing_fields = [
            field for field in REQUIRED_FIELDS
            if field not in data
        ]

        if missing_fields:
            return (
                "Missing required field(s): "
                + ", ".join(sorted(missing_fields))
            )

    # Validate fields that are present
    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return "name is required and must not be empty."

    if "description" in data:
        if (
            not isinstance(data["description"], str)
            or not data["description"].strip()
        ):
            return "description is required and must not be empty."

    if "status" in data:
        if data["status"] not in VALID_STATUSES:
            return (
                "Invalid status. Status must be one of: "
                '"Not Started", "In Progress", or "Completed".'
            )

    if "target_date" in data:
        target_date = data["target_date"]

        if not isinstance(target_date, str):
            return "target_date must be a string in YYYY-MM-DD format."

        # This makes sure the format contains exactly two-digit month/day
        date_pattern = r"^\d{4}-\d{2}-\d{2}$"

        if not re.match(date_pattern, target_date):
            return "target_date must use YYYY-MM-DD format."

        # This checks that the date is a real calendar date
        try:
            datetime.strptime(target_date, "%Y-%m-%d")
        except ValueError:
            return "target_date must be a valid calendar date."

    return None


def find_course_by_id(courses, course_id):
    """
    Find a course by its integer ID.

    Returns:
        The matching course dictionary, or None if not found.
    """
    return next(
        (
            course
            for course in courses
            if course.get("id") == course_id
        ),
        None,
    )


@app.errorhandler(DataFileError)
def handle_data_file_error(error):
    """
    Return a helpful JSON response when courses.json cannot be
    read, created, or written.
    """
    return jsonify({
        "error": str(error),
    }), 500


@app.errorhandler(500)
def handle_internal_server_error(error):
    """Return a JSON response for unexpected server errors."""
    return jsonify({
        "error": "An unexpected server error occurred.",
    }), 500


@app.post("/api/courses")
def create_course():
    """
    Add a new course.

    Expected JSON body:

    {
        "name": "Flask REST APIs",
        "description": "Learn how to build APIs with Flask.",
        "target_date": "2026-12-31",
        "status": "Not Started"
    }
    """
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "error": "Request body must contain valid JSON.",
        }), 400

    validation_error = validate_course_data(data)

    if validation_error:
        return jsonify({
            "error": validation_error,
        }), 400

    courses = load_courses()

    # Create a new course with an automatically generated ID and timestamp
    new_course = {
        "id": get_next_course_id(courses),
        "name": data["name"].strip(),
        "description": data["description"].strip(),
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().astimezone().isoformat(),
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


@app.get("/api/courses")
def get_all_courses():
    """Return every course stored in courses.json."""
    courses = load_courses()

    return jsonify(courses), 200


@app.get("/api/courses/<int:course_id>")
def get_course(course_id):
    """Return one course using its ID."""
    courses = load_courses()
    course = find_course_by_id(courses, course_id)

    if course is None:
        return jsonify({
            "error": f"Course with ID {course_id} was not found.",
        }), 404

    return jsonify(course), 200


@app.put("/api/courses/<int:course_id>")
def update_course(course_id):
    """
    Replace an existing course.

    PUT requires all editable course fields:
    name, description, target_date, and status.

    The existing ID and created_at timestamp are preserved.
    """
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "error": "Request body must contain valid JSON.",
        }), 400

    validation_error = validate_course_data(data)

    if validation_error:
        return jsonify({
            "error": validation_error,
        }), 400

    courses = load_courses()
    course = find_course_by_id(courses, course_id)

    if course is None:
        return jsonify({
            "error": f"Course with ID {course_id} was not found.",
        }), 404

    # Update editable values while preserving id and created_at
    course["name"] = data["name"].strip()
    course["description"] = data["description"].strip()
    course["target_date"] = data["target_date"]
    course["status"] = data["status"]

    save_courses(courses)

    return jsonify(course), 200


@app.delete("/api/courses/<int:course_id>")
def delete_course(course_id):
    """Delete a course using its ID."""
    courses = load_courses()
    course = find_course_by_id(courses, course_id)

    if course is None:
        return jsonify({
            "error": f"Course with ID {course_id} was not found.",
        }), 404

    # Create a new list without the course being deleted
    remaining_courses = [
        existing_course
        for existing_course in courses
        if existing_course.get("id") != course_id
    ]

    save_courses(remaining_courses)

    return jsonify({
        "message": f"Course with ID {course_id} was deleted.",
    }), 200


if __name__ == "__main__":
    # ensure_data_file() makes sure courses.json exists on startup
    ensure_data_file()

    # Debug mode is useful while learning and developing locally
    app.run(debug=True)