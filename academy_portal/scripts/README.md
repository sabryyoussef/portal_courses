# Academy Portal Demo Data Loader

This script loads demo data directly into the PostgreSQL database for the Academy Portal module.

## Prerequisites

- Python with `psycopg2` installed
- PostgreSQL database with Odoo installed
- Academy Portal module installed

## Installation

Install required Python package:
```bash
pip install psycopg2-binary
```

Or if you're using the Odoo venv:
```bash
venv\Scripts\pip install psycopg2-binary
```

## Configuration

Edit `load_demo_data.py` and update the database configuration:

```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'odoo19',  # Your database name
    'user': 'odoo',        # Your PostgreSQL user
    'password': 'odoo'     # Your PostgreSQL password
}
```

## Usage

Run the script:
```bash
python scripts/load_demo_data.py
```

Or with Odoo venv:
```bash
venv\Scripts\python.exe scripts/load_demo_data.py
```

## What it does

The script will:
1. Create 3 instructor partners (Dr. John Smith, Prof. Sarah Johnson, Michael Williams)
2. Create 7 courses with different levels and prices
3. Create website menu items (Academy → All Courses)
4. Set all courses to published and visible on website

## Demo Courses Created

1. **PMP® Certification Training** - $2,500 (Intermediate)
2. **Mastering Leadership Skills** - $3,200 (Intermediate)
3. **Data Science Fundamentals** - $4,500 (Beginner)
4. **Agile & Scrum Master Certification** - $2,800 (Intermediate)
5. **Digital Marketing Mastery** - $1,800 (Beginner)
6. **Cybersecurity Essentials** - $3,900 (Advanced)
7. **Introduction to Professional Development** - Free (Beginner)

## After Running

1. Restart your Odoo server
2. Visit `http://localhost:8069/academy`
3. The courses should be visible on the website
4. The "Academy" menu should appear in the website header
