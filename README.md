"# vigilant-computing-machine" 
# Django Project

A Django web application built with Python and Django.

## Project Structure

```text
JAN/
├── Courage/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── got.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── myproject/
│   └── Django project configuration
│
├── venv/
│   └── Python virtual environment
│
├── db.sqlite3
├── manage.py
└── README.md
```

## Requirements

* Python 3.x
* Django
* Git

## Installation

Clone the repository:

```bash
git clone https://github.com/courageobende/vigilant-computing-machine.git
cd vigilant-computing-machine
```

Create and activate a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install Django:

```bash
pip install django
```

## Database Setup

Run the migrations:

```bash
python manage.py migrate
```

## Running the Server

Start the Django development server:

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

## Django App

The main application in this project is `Courage`.

It contains:

* `models.py` — database models
* `views.py` — application logic and responses
* `admin.py` — Django admin configuration
* `tests.py` — application tests
* `apps.py` — application configuration
* `migrations/` — database migration files

## Development

After making changes to the models, create migrations:

```bash
python manage.py makemigrations
```

Then apply them:

```bash
python manage.py migrate
```

## Git

To save and push changes to GitHub:

```bash
git add .
git commit -m "Update project"
git push
```

## License

This project is for educational and development purposes.
