# Database Interface

A Flask web application built as part of a university module on database interface development. The app allows users to interact with a database through a web interface, with data stored and retrieved using SQLite.

## Built With

- Python (Flask)
- SQLite
- HTML / Jinja2 templates

## Features

- Web interface for viewing and submitting data
- Database models defined with SQLAlchemy (`models.py`)
- Data loading and seeding via `load_data.py`
- Jinja2 templates for rendering pages server-side
- Configured with a separate `config.py` for app settings

## How It Works

The app uses Flask to handle routing and serve pages, with SQLAlchemy managing the database layer. Users can interact with the data through the browser, with changes persisted to a local SQLite database (`comments.db`).

## Module

Built for the Database Interface Development module at Ulster University.
