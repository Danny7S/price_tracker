## Live Application

https://danielsl.eu.pythonanywhere.com/

# Price Tracker

Price Tracker is a Django web application that allows users
to compare product prices across different stores, create
personal watchlists and receive price alerts.

## Features

- User registration, authentication and profile management
- Custom user model
- Customer and Contributor groups
- Groups, permissions and object ownership
- Product, category, store and price management
- Product search, filtering and sorting
- Personal watchlists
- Price alerts
- Asynchronous price monitoring
- REST API
- Custom template tags and filters
- Custom 404 and 500 error pages
- Responsive Bootstrap interface
- 20 automated tests

## Technologies

- Python 3.13
- Django
- Django REST Framework
- SQLite
- Bootstrap 5
- Pillow
- asyncio
- python-dotenv

## Project Structure

| Application | Responsibility |
|---|---|
| accounts | Authentication and user profiles |
| catalog | Products and categories |
| stores | Store management |
| prices | Product prices and price comparison |
| watchlist | Personal product watchlists |
| alerts | Price alerts and asynchronous monitoring |
| api | REST API endpoints |

## Local Installation

Clone the repository:

    git clone https://github.com/Danny7S/price_tracker.git
    cd price_tracker

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

On Linux or macOS:

    source .venv/bin/activate

Install the dependencies:

    python -m pip install -r requirements.txt

Apply database migrations:

    python manage.py migrate

Configure the user groups:

    python manage.py setup_groups

Create an administrator account:

    python manage.py createsuperuser

Start the development server:

    python manage.py runserver

Open http://127.0.0.1:8000/

## Environment Variables

Use the provided .env.example as a configuration template.

- SECRET_KEY: Django secret key
- DEBUG: True for development, False for production
- ALLOWED_HOSTS: Allowed application hostnames
- CSRF_TRUSTED_ORIGINS: Trusted origins for POST requests

The actual .env file should not be committed to GitHub.

## User Roles

Customer:
- Browse products and compare prices
- Manage personal watchlists
- Manage personal price alerts

Contributor:
- Includes customer functionality
- Create and manage owned products, stores and prices

Administrator:
- Manage users, permissions and application data

Newly registered users are assigned to the Customer group.

## REST API

| Method | Endpoint | Access |
|---|---|---|
| GET | /api/products/ | Public |
| GET | /api/alerts/ | Authenticated users with permission |

The alerts endpoint returns only the current user's alerts.

## Asynchronous Processing

Run a single price alert check:

    python manage.py check_alerts

Run continuous price monitoring:

    python manage.py check_alerts --watch

The worker checks prices every 60 seconds and activates
alerts when the target price has been reached.

The free hosting plan does not support a permanent
background worker. Continuous monitoring can be demonstrated
locally, and individual checks can be run on the server.

## Automated Tests

Run all tests:

    python manage.py test

Run tests with detailed output:

    python manage.py test --verbosity=2

The project includes 20 automated tests covering
authentication, permissions, ownership, form validation,
price alerts and REST API functionality.

## Author

Daniel Slavchev

SoftUni - Django Advanced Project