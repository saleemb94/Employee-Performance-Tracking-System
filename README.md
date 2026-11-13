# Employee Performance Tracking System

A PostgreSQL database with a Python desktop GUI for tracking tenders, customers, medical device installations, and the performance of sales employees.

This was built as a university database course project. **All data is fictional.**

## What it does

A company bids on tenders offered by customers. Each tender has an ID, a title, an announcement date, and a submission date, and ends up either **won** or **lost**. The system records:

- **Employees** and their yearly sales targets
- **Customers** and the employee who manages each one
- **Tenders**, the items offered in them, and whether they were won or lost (with the winning company for lost tenders)
- **Installations** of medical devices delivered under won tenders, including delivery date, installation date, and warranty

From the GUI you can add, update, and delete records, browse each table, and view yearly reports on employee performance, tenders, and installations.

## Tech stack

- **PostgreSQL** for the database
- **Python** with **psycopg2** for database access
- **PySimpleGUI** for the desktop interface

## Project structure

```
db_project/
  create_table.py         creates the tables
  config.py               reads connection settings from database.ini
  main.py                 insert functions for each table
  experiment.py           queries, updates, deletes, and reports
  GUI.py                  the desktop interface
  database.ini.example    template for your local connection settings
requirements.txt
```

## How to run

1. Install PostgreSQL and create an empty database, for example `tendersdb`.
2. Install the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your connection settings:
   ```bash
   cd db_project
   cp database.ini.example database.ini
   ```
   Then edit `database.ini` with your own PostgreSQL user and password. This file is ignored by git, so your credentials are never committed.
4. Create the tables:
   ```bash
   python create_table.py
   ```
5. Start the GUI:
   ```bash
   python GUI.py
   ```
