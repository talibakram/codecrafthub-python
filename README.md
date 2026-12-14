# CodeCraftHub

CodeCraftHub is a beginner-friendly REST API for tracking courses that developers want to learn.

The application is built with:

- Python
- Flask
- JSON file storage
- REST API conventions

No database, authentication, or user management is required. Course information is stored in a local file named `courses.json`.

This project is designed to help beginners practice:

- HTTP methods
- REST API endpoints
- JSON request and response data
- CRUD operations
- HTTP status codes
- Basic input validation
- Reading and writing files with Python

---

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [Features](#-features)
3. [Course Data Structure](#-course-data-structure)
4. [Installation](#-installation)
5. [Project Structure](#-project-structure)
6. [Running the Application](#-running-the-application)
7. [REST API Basics](#-rest-api-basics)
8. [API Documentation](#-api-documentation)
   - [Create a Course](#1-create-a-course)
   - [Get All Courses](#2-get-all-courses)
   - [Get One Course](#3-get-one-course)
   - [Update a Course](#4-update-a-course)
   - [Delete a Course](#5-delete-a-course)
9. [Error Responses](#-error-responses)
10. [Testing the API](#-testing-the-api)
11. [Troubleshooting](#-troubleshooting)
12. [Data Storage](#-data-storage)
13. [Beginner REST API Concepts](#-beginner-rest-api-concepts)
14. [Security and Production Notes](#-security-and-production-notes)
15. [License](#-license)

---

## 📌 Project Overview

CodeCraftHub supports the following features:

- Create a new course
- View all courses
- View one course by ID
- Update an existing course
- Delete a course
- Automatically generate course IDs
- Automatically record course creation timestamps
- Validate required fields
- Validate course status values
- Validate target dates
- Automatically create `courses.json`
- Return helpful JSON error messages
- Store data without a database

## ✨ Features

Each course contains the following information:

```json
{
  "id": 1,
  "name": "Flask REST APIs",
  "description": "Learn how to build REST APIs with Flask.",
  "target_date": "2026-12-31",
  "status": "Not Started",
  "created_at": "2026-12-14T10:30:00+00:00"
}
```

### Course Fields

| Field         | Required | Description                                       |
| ------------- | -------- | ------------------------------------------------- |
| `id`          | No       | Automatically generated integer starting from `1` |
| `name`        | Yes      | The course name                                   |
| `description` | Yes      | A description of the course                       |
| `target_date` | Yes      | Target completion date in `YYYY-MM-DD` format     |
| `status`      | Yes      | `Not Started`, `In Progress`, or `Completed`      |
| `created_at`  | No       | Automatically generated creation timestamp        |

### Valid Status Values

The `status` field must contain exactly one of the following values:

- `Not Started`
- `In Progress`
- `Completed`

Status values are case-sensitive. For example, `completed` is not valid.

---

## ⚙️ Installation

### Requirements

Before installing the project, make sure you have:

- Python 3.8 or newer
- A terminal or command prompt
- `curl`, Postman, or another API testing tool

You can check your Python version with:

```bash
python --version
```

On some systems, use:

```bash
python3 --version
```

### 1. Clone or Download the Project

If the project is hosted in a Git repository, clone it with:

```bash
git clone https://github.com/your-username/codecrafthub.git
```

Move into the project directory:

```bash
cd codecrafthub
```

If you downloaded a ZIP file, extract it and open a terminal inside the extracted project folder.

### 2. Create a Virtual Environment

A virtual environment keeps this project's Python packages separate from other projects.

**macOS and Linux**

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

**Windows Command Prompt**

```cmd
python -m venv venv
venv\Scripts\activate
```

**Windows PowerShell**

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

After activation, your terminal may show `(venv)` at the beginning of the command prompt.

### 3. Install Flask

Install Flask with:

```bash
pip install Flask
```

If your system uses `pip3`, run:

```bash
pip3 install Flask
```

If the project includes a `requirements.txt` file, you can install all dependencies with:

```bash
pip install -r requirements.txt
```

A basic `requirements.txt` file can contain:

```text
Flask
```

---

## 📁 Project Structure

The project can have this structure:

```text
codecrafthub/
├── app.py
├── courses.json
├── requirements.txt
└── README.md
```

### File Explanations

**1. `app.py`**

This is the main Flask application.

It contains:

- Flask configuration
- API routes
- Course validation
- JSON file loading
- JSON file saving
- Error handling
- Application startup code

**2. `courses.json`**

This file stores all course data.

If the file does not exist, the application creates it automatically with:

```json
[]
```

The file contains a JSON list of course objects, for example:

```json
[
  {
    "id": 1,
    "name": "Flask REST APIs",
    "description": "Learn how to build REST APIs with Flask.",
    "target_date": "2026-12-31",
    "status": "Not Started",
    "created_at": "2026-12-14T10:30:00+00:00"
  }
]
```

**3. `requirements.txt`**

This file lists the Python packages required by the project.

Example:

```text
Flask
```

**4. `README.md`**

This documentation file explains how to install, run, use, and test CodeCraftHub.

---

## ▶️ Running the Application

Make sure your virtual environment is activated, then run:

```bash
python app.py
```

On some systems, use:

```bash
python3 app.py
```

You should see output similar to:

```text
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

The API is now available at:

```text
http://127.0.0.1:5000
```

The application automatically creates `courses.json` if it does not already exist.

To stop the server, press:

```text
Ctrl+C
```

---

## 🌐 REST API Basics

REST APIs allow applications to communicate using HTTP requests.

Each request usually contains:

- An HTTP method
- A URL
- Optional headers
- Optional JSON data

### HTTP Methods Used by CodeCraftHub

| Method   | Purpose                  |
| -------- | ------------------------ |
| `POST`   | Create a new course      |
| `GET`    | Read course information  |
| `PUT`    | Update a complete course |
| `DELETE` | Delete a course          |

### Common HTTP Status Codes

| Status Code                 | Meaning                             |
| --------------------------- | ----------------------------------- |
| `200 OK`                    | Request succeeded                   |
| `201 Created`               | A new course was created            |
| `400 Bad Request`           | The request data is invalid         |
| `404 Not Found`             | The requested course does not exist |
| `500 Internal Server Error` | A server or file error occurred     |

---

# 📚 API Documentation

The following sections describe all available API endpoints, including request methods, URLs, cURL examples, and successful responses.

**Base URL:**

```text
http://127.0.0.1:5000
```

### Endpoint Summary

| Method   | Endpoint            | Description      |
| -------- | ------------------- | ---------------- |
| `POST`   | `/api/courses`      | Add a new course |
| `GET`    | `/api/courses`      | Get all courses  |
| `GET`    | `/api/courses/<id>` | Get one course   |
| `PUT`    | `/api/courses/<id>` | Update a course  |
| `DELETE` | `/api/courses/<id>` | Delete a course  |

## 1. Create a Course

Creates a new course.

**Request:**

```http
POST /api/courses
Content-Type: application/json
```

### Example Using cURL

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Flask REST APIs",
    "description": "Learn how to build REST APIs with Python and Flask.",
    "target_date": "2026-12-31",
    "status": "Not Started"
  }'
```

### Successful Response

**Status:** `201 Created`

**Response:**

```json
{
  "id": 1,
  "name": "Flask REST APIs",
  "description": "Learn how to build REST APIs with Python and Flask.",
  "target_date": "2026-12-31",
  "status": "Not Started",
  "created_at": "2026-12-14T10:30:00+00:00"
}
```

The `id` and `created_at` values are generated automatically.

## 2. Get All Courses

Returns all available courses.

**Request:**

```http
GET /api/courses
```

### Example Using cURL

```bash
curl -i -X GET http://127.0.0.1:5000/api/courses
```

### Successful Response

**Status:** `200 OK`

**Response:**

```json
[
  {
    "id": 1,
    "name": "Flask REST APIs",
    "description": "Learn how to build REST APIs with Python and Flask.",
    "target_date": "2026-12-31",
    "status": "Not Started",
    "created_at": "2026-12-14T10:30:00+00:00"
  }
]
```

If there are no courses, the response is:

```json
[]
```

## 3. Get One Course

Returns a specific course by its ID.

Replace `1` with the ID of the course you want to retrieve.

**Request:**

```http
GET /api/courses/1
```

### Example Using cURL

```bash
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

### Successful Response

**Status:** `200 OK`

**Response:**

```json
{
  "id": 1,
  "name": "Flask REST APIs",
  "description": "Learn how to build REST APIs with Python and Flask.",
  "target_date": "2026-12-31",
  "status": "Not Started",
  "created_at": "2026-12-14T10:30:00+00:00"
}
```

## 4. Update a Course

The `PUT` endpoint replaces the editable information for a course.

You must provide all of these fields:

- `name`
- `description`
- `target_date`
- `status`

The existing `id` and `created_at` values are preserved.

**Request:**

```http
PUT /api/courses/1
Content-Type: application/json
```

### Example Using cURL

```bash
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Advanced Flask REST APIs",
    "description": "Build and test production-style REST APIs with Flask.",
    "target_date": "2027-01-31",
    "status": "In Progress"
  }'
```

### Successful Response

**Status:** `200 OK`

**Response:**

```json
{
  "id": 1,
  "name": "Advanced Flask REST APIs",
  "description": "Build and test production-style REST APIs with Flask.",
  "target_date": "2027-01-31",
  "status": "In Progress",
  "created_at": "2026-12-14T10:30:00+00:00"
}
```

## 5. Delete a Course

Deletes a course by its ID.

Replace `1` with the ID of the course to delete.

**Request:**

```http
DELETE /api/courses/1
```

### Example Using cURL

```bash
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

### Successful Response

**Status:** `200 OK`

**Response:**

```json
{
  "message": "Course with ID 1 was deleted."
}
```

---

## ⚠️ Error Responses

The API returns JSON error messages when something goes wrong.

### 1. Missing Required Fields

**Request:**

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response:**

**Status:** `400 Bad Request`

```json
{
  "error": "Missing required field(s): description, name, status, target_date"
}
```

### 2. Invalid Status

**Request:**

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals.",
    "target_date": "2027-02-01",
    "status": "Started"
  }'
```

**Response:**

**Status:** `400 Bad Request`

```json
{
  "error": "Invalid status. Status must be one of: \"Not Started\", \"In Progress\", or \"Completed\"."
}
```

### 3. Invalid Date Format

**Request:**

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals.",
    "target_date": "02-01-2027",
    "status": "Not Started"
  }'
```

**Response:**

**Status:** `400 Bad Request`

```json
{
  "error": "target_date must use YYYY-MM-DD format."
}
```

### 4. Course Not Found

**Request:**

```bash
curl -i -X GET http://127.0.0.1:5000/api/courses/9999
```

**Response:**

**Status:** `404 Not Found`

```json
{
  "error": "Course with ID 9999 was not found."
}
```

The same `404` behavior applies when trying to update or delete a course that does not exist.

---

## 🧪 Testing the API

### 1. Testing with cURL

`curl` is a command-line tool for sending HTTP requests.

First, make sure the application is running:

```bash
python app.py
```

Then open another terminal window and run:

```bash
curl http://127.0.0.1:5000/api/courses
```

The `-i` option displays the response headers and HTTP status code:

```bash
curl -i http://127.0.0.1:5000/api/courses
```

### 2. Recommended Test Order

For an easy introduction, run the tests in this order:

1. Create a course.
2. Get all courses.
3. Get the course by ID.
4. Update the course.
5. Get the course again.
6. Delete the course.
7. Try to get the deleted course.
8. Test invalid input.

### 3. Create a Test Course

```bash
curl -i -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "HTTP Fundamentals",
    "description": "Learn HTTP methods and status codes.",
    "target_date": "2027-01-15",
    "status": "Not Started"
  }'
```

### 4. Retrieve All Courses

```bash
curl -i http://127.0.0.1:5000/api/courses
```

### 5. Update Course ID 1

```bash
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "HTTP Fundamentals",
    "description": "Learn HTTP methods, status codes, headers, and responses.",
    "target_date": "2027-01-20",
    "status": "In Progress"
  }'
```

### 6. Delete Course ID 1

```bash
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

### 7. Testing with Postman or Insomnia

You can also test the API using a graphical tool such as Postman or Insomnia.

For a `POST` or `PUT` request:

1. Create a new request.
2. Select the HTTP method.
3. Enter the request URL.
4. Select the `Body` tab.
5. Select `raw`.
6. Select `JSON`.
7. Enter the JSON payload.
8. Send the request.
9. Check the status code and response body.

**Example URL:**

```text
http://127.0.0.1:5000/api/courses
```

**Example JSON Body:**

```json
{
  "name": "Python Basics",
  "description": "Learn Python fundamentals.",
  "target_date": "2027-02-01",
  "status": "Not Started"
}
```

---

## 🔧 Troubleshooting

This section covers common problems and their possible solutions.

### 1. `python: command not found`

Your system may use `python3` instead of `python`.

Try:

```bash
python3 app.py
```

You can also check whether Python is installed:

```bash
python3 --version
```

On Windows, reinstall Python and make sure you select the option to add Python to your PATH.

### 2. `No module named flask`

Flask is not installed in the active Python environment.

Activate the virtual environment and install Flask:

```bash
pip install Flask
```

Then try again:

```bash
python app.py
```

### 3. Port 5000 Is Already in Use

Another application may already be using port `5000`.

Stop the other application, or change the port in `app.py`:

```python
app.run(debug=True, port=5001)
```

Then use:

```text
http://127.0.0.1:5001
```

for your requests.

### 4. Connection Refused

This usually means the Flask server is not running.

Start it with:

```bash
python app.py
```

Then check:

```text
http://127.0.0.1:5000/api/courses
```

Make sure you are using the correct port.

### 5. `404 Not Found`

Check the URL and HTTP method carefully.

**Correct Examples:**

```http
GET http://127.0.0.1:5000/api/courses
GET http://127.0.0.1:5000/api/courses/1
POST http://127.0.0.1:5000/api/courses
PUT http://127.0.0.1:5000/api/courses/1
DELETE http://127.0.0.1:5000/api/courses/1
```

Common mistakes include:

- Forgetting `/api`
- Using `/course` instead of `/courses`
- Using the wrong course ID
- Sending a `POST` request to a `GET` endpoint

### 6. `400 Bad Request`

A `400` response usually means the request data is invalid.

Check that:

- The request contains valid JSON.
- The `Content-Type` header is included.
- All required fields are present.
- The status is valid.
- The target date uses `YYYY-MM-DD`.
- The name and description are not empty.

**Correct Header:**

```http
Content-Type: application/json
```

### 7. `courses.json` Contains Invalid JSON

The file must contain a valid JSON list.

A valid empty file looks like this:

```json
[]
```

A valid file containing one course looks like this:

```json
[
  {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals.",
    "target_date": "2027-02-01",
    "status": "Not Started",
    "created_at": "2026-12-14T10:30:00+00:00"
  }
]
```

If the file is corrupted and you do not need the existing courses, replace its contents with:

```json
[]
```

### 8. File Read or Write Errors

The application needs permission to read and write `courses.json`.

Check that:

- The project directory exists.
- `courses.json` is not locked by another program.
- You have permission to modify the project directory.
- The file is not read-only.
- The JSON file is valid.

### 9. IDs Do Not Start at 1

Course IDs start at `1` only when there are no existing courses.

The application generates a new ID by taking the highest existing ID and adding `1`.

For example, if the highest existing ID is `5`, the next course receives ID `6`.

Deleting a course does not cause its ID to be reused.

### 10. The Response Is Not Formatted Nicely

JSON formatting depends on the command-line tool and terminal.

The API returns valid JSON even if it appears on one line.

You can use a tool such as `jq` to format responses:

```bash
curl http://127.0.0.1:5000/api/courses | jq
```

If `jq` is not installed, you can view the response in a browser, Postman, or Insomnia.

---

## 💾 Data Storage

CodeCraftHub does not use a database.

All course data is stored in:

```text
courses.json
```

The application loads this file when it receives a request and saves updated data after creating, updating, or deleting a course.

This approach is useful for learning because the data is easy to inspect:

```json
[
  {
    "id": 1,
    "name": "Flask REST APIs",
    "description": "Learn how to build REST APIs with Flask.",
    "target_date": "2026-12-31",
    "status": "Completed",
    "created_at": "2026-12-14T10:30:00+00:00"
  }
]
```

A JSON file is suitable for this small learning project. Larger applications would normally use a database because databases provide better support for:

- Multiple users
- Concurrent requests
- Searching and filtering
- Data relationships
- Transactions
- Larger amounts of data

---

## 📖 Beginner REST API Concepts

### 1. Resource

A resource is something managed by an API.

In CodeCraftHub, the main resource is a course.

The course collection is represented by:

```text
/api/courses
```

A single course is represented by:

```text
/api/courses/1
```

### 2. Collection URL

This URL represents all courses:

```text
/api/courses
```

It is used for:

- `POST` to create a course
- `GET` to retrieve all courses

### 3. Individual Resource URL

This URL represents one course:

```text
/api/courses/1
```

It is used for:

- `GET` to retrieve one course
- `PUT` to update one course
- `DELETE` to delete one course

### 4. JSON

JSON is a common format for exchanging data between applications.

**Example:**

```json
{
  "name": "Python Basics",
  "description": "Learn Python fundamentals.",
  "target_date": "2027-02-01",
  "status": "Not Started"
}
```

---

## 🔐 Security and Production Notes

This project is intended for learning and local development.

It does not currently include:

- Authentication
- User accounts
- Authorization
- Database storage
- Request rate limiting
- Production web server configuration

For production use, consider adding:

- A database such as SQLite or PostgreSQL
- User authentication
- Input length limits
- Secure configuration
- Logging
- Automated tests
- A production WSGI server
- Safer file-writing techniques

**Important:** Do not use Flask's debug mode for a public production deployment.

---

## 📄 License

This project is intended as an educational example for learning Python, Flask, JSON storage, and REST API development.
