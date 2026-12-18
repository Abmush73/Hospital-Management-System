## Project Structure

```
Hospital-Management-System/
│
├── main.py              # Menus, user interface and program entry point
├── hospital.py          # Hospital class (business logic layer)
├── database.py          # SQLite database operations
├── auth.py              # Password hashing, security answers and login
├── validators.py        # Input validation functions
├── patient.py           # Patient class
├── doctor.py            # Doctor class
├── appointment.py       # Appointment class
├── consultation.py      # Consultation class
├── medicine.py          # Medicine class
├── prescription_item.py # Prescription line class
├── bill.py              # Bill class
├── user.py              # User class
├── README.md
└── ROADMAP.md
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

### Version 3.1

Completed:

- Forgot password with security questions (answers stored hashed)
- Pharmacy module with medicines, unit prices, stock and availability
- Pharmacist role with medicine management and dispensing screens
- Itemized prescriptions: doctors choose medicines, quantity and dosage
- Stock is reduced only when the pharmacist dispenses a medicine
- The price is saved on each prescription line
- Automatic medication cost in billing, calculated from dispensed medicines
- Validation for quantities, prices and medicine names
- Automatic database upgrade for older databases

### Previous Versions

**Version 3.0**
- Doctor management module (admin only)
- Appointment scheduling with double-booking protection
- Consultations with diagnosis and prescription
- Billing system with automatic totals
- Login system with admin, staff and doctor roles
- Hashed passwords

**Version 2.0**
- Refactored the application into multiple modules
- Migrated from text file storage to SQLite
- Added automatic Patient ID generation
- Implemented CRUD operations
- Added input validation

## Planned Features

Version 4.0

- Change password option
- Cancel or expire prescribed medicine that is never collected
- Foreign key enforcement in the database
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

On the first run, the program asks you to create the admin account and choose a security question. Log in, register a doctor, and create logins for staff, doctors and pharmacists from the Users menu.

## About Me

I'm Abdulbaqi Mustapha, a Software Engineering student with a passion for Python, Artificial Intelligence, and Software Development.

I'm currently building projects to strengthen my programming skills while preparing for a career in AI and Machine Learning.

## Acknowledgements

This project is part of my continuous learning journey, where every version introduces new concepts and improvements as I grow as a software engineer.