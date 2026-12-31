# Contact Management System

A desktop-based Contact Management System developed with Python. This project provides a simple interface for managing contacts and includes a RESTful API for handling contact data.

## Features

- Add new contacts
- View all saved contacts
- Edit existing contact information
- Delete contacts
- Search contacts by first name, last name, or phone number
- Validate contact information
- Prevent duplicate phone numbers
- RESTful API for contact management
- API documentation using Swagger UI
- Unit testing with Python's unittest framework

## Technologies Used

- **Python** – Main programming language
- **CustomTkinter** – Desktop graphical user interface
- **SQLite** – Database management
- **Flask** – REST API development
- **Flasgger / Swagger UI** – API documentation and testing
- **unittest** – Unit testing
- **Postman** – API testing
- **Git & GitHub** – Version control

## Project Architecture

The project follows a layered architecture (N-Layer Architecture) to separate responsibilities and improve maintainability.

### Architecture Layers

- **Presentation Layer:** Handles the desktop user interface using CustomTkinter.
- **Business Logic Layer:** Handles application logic, data validation, and business rules.
- **Data Access Layer:** Provides an interface for database operations and implements the SQLite repository.
- **Database Layer:** Manages SQLite database connections.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AnitaNajafi/phonebook
cd phonebook
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install customtkinter flask flasgger
```

SQLite is included with Python and does not require a separate installation.

## Running the Application

To launch the desktop application:

```bash
python main.py
```

## REST API

The project also provides a RESTful API developed with Flask.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/contacts` | Retrieve all contacts |
| POST | `/api/contacts` | Add a new contact |
| PUT | `/api/contacts/{contact_id}` | Update a contact |
| DELETE | `/api/contacts/{contact_id}` | Delete a contact |

### Running the API

```bash
python api/app.py
```

### Swagger Documentation

After starting the API, open the following URL in your browser:

```text
http://127.0.0.1:5000/apidocs/
```

Swagger UI provides interactive API documentation and allows users to send requests and test the available endpoints.

## Testing

Unit tests are implemented using Python's built-in `unittest` framework.

The tests cover:

- Contact creation and validation
- Duplicate phone number prevention
- Contact updates
- Contact deletion
- Contact search
- Retrieving contact information

Run the tests using:

```bash
python -m unittest tests.test_contact_service -v
```

API endpoints were also tested using Postman and Swagger UI.

## Project Goal

This project was developed as a software development learning project to practice Python programming, object-oriented programming, layered architecture, database operations, REST API development, and software testing.

