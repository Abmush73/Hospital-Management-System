# Hospital Management System

## About the Project

This Hospital Management System is a command-line application developed in Python as part of my software engineering and Python learning 
journey.

The project began as a simple patient registration program and has gradually evolved into a modular application using Object-Oriented Programming (OOP)
and SQLite for persistent data storage, with role-based login for hospital staff.

My goal is not only to build a functional hospital management system but also to learn professional software development practices, database design, 
version control with Git, and application architecture.

## Current Features

**Patients**
- Register, view, search, update and delete patients
- Automatic Patient ID generation

**Doctors (admin only)**
- Register, view, search, update and delete doctors
- Automatic sequential Doctor IDs (e.g. DR-2026-001)

**Appointments**
- Book appointments between a patient and a doctor
- Double-booking protection for doctors
- View, search and cancel appointments

**Consultations**
- Doctors view their own appointments
- Doctors record a diagnosis and prescription to complete an appointment

**Billing**
- Generate a bill for a completed appointment
- Automatic total calculation (consultation fee + medication cost)
- Mark bills as paid

**Security and access control**
- Login system with salted, hashed passwords (no plain-text passwords)
- Three roles: admin, staff and doctor
- First-run setup creates the initial admin account

**General**
- SQLite database storage
- Input validation (names, age, phone, email, dates, times and amounts)
- Modular Object-Oriented Architecture

## User Roles

| Role | What they can do |
|---|---|
| Admin | Everything: patients, doctors, appointments, billing, user accounts |
| Staff (e.g. nurses) | Register, view, search and update patients, book appointments, handle billing |
| Doctor | View their own appointments, record diagnosis and prescription |

## Technologies Used

- Python 3
- SQLite3
- Object-Oriented Programming (OOP)
- Git
- GitHub

No external packages are required.

## Project Structure

```
Hospital-Management-System/
│
├── main.py              # Menus, user interface and program entry point
├── hospital.py          # Hospital class (business logic layer)
├── database.py          # SQLite database operations
├── auth.py              # Password hashing and login
├── validators.py        # Input validation functions
├── patient.py           # Patient class
├── doctor.py            # Doctor class
├── appointment.py       # Appointment class
├── consultation.py      # Consultation class
├── bill.py              # Bill class
├── user.py              # User class
├── README.md
```

`hospital.db` is created automatically on the first run and is not stored in the repository.

## Learning Objectives

This project is helping me learn and practice:

- Python programming
- Object-Oriented Programming
- SQLite database management
- Software architecture
- Authentication and role-based access control
- Git and GitHub
- Writing clean and maintainable code
- Preparing for AI and Machine Learning development

## Current Version

### Version 3.0

Completed:

- Doctor management module (admin only)
- Appointment scheduling with double-booking protection
- Consultations with diagnosis and prescription
- Billing system with automatic totals
- Login system with admin, staff and doctor roles
- Hashed passwords

### Previous Versions

**Version 2.0**
- Refactored the application into multiple modules
- Migrated from text file storage to SQLite
- Added automatic Patient ID generation
- Implemented CRUD operations
- Added input validation

## Planned Features

Version 4.0

- Medicine price list, with prescriptions feeding into the bill automatically
- Change password option
- Automated tests

Future Versions

- Desktop GUI
- Web Application
- Mobile Application
- AI-powered Assistant
- Reporting and Analytics

## Running the Project

Clone the repository and navigate to the project folder:

```bash
git clone https://github.com/Abmush73/Hospital-Management-System.git
cd Hospital-Management-System
```

Run:

```bash
python main.py
```

On the first run, the program asks you to create the admin account. Log in with it, register a doctor, and create logins for staff and doctors from the Users menu.

## About Me

I'm Abdulbaqi Mustapha, a Software Engineering student with a passion for Python, Artificial Intelligence, and Software Development.

I'm currently building projects to strengthen my programming skills while preparing for a career in AI and Machine Learning.

## Acknowledgements

This project is part of my continuous learning journey, where every version introduces new concepts and improvements as I grow as a software engineer.