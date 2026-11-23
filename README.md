# Childcare Facilities Data Manager

A Flask web application for browsing, searching, editing and visualizing an open-data set of licensed early-learning and childcare facilities. The CSV data is loaded into MySQL, managed through a CRUD interface, and summarized in an interactive Dash dashboard.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Dash](https://img.shields.io/badge/Dash-008DE4?logo=plotly&logoColor=white)

> Practical project for CST8002 (Programming Language Research Project) at Algonquin College.

## Features

- **Data import:** reads the facilities CSV and loads it into a MySQL database.
- **Browse:** step through records with next/back navigation, or reload the original data.
- **CRUD:** add, edit and delete facilities through Flask-WTF forms styled with Bootstrap 5.
- **Search** across the records.
- **Dashboard:** a Dash app mounted inside Flask that charts the data.
- **Tests** for the controller layer.

## Architecture

The code follows a layered, MVC-style structure:

| Folder | Layer |
|---|---|
| `Persistence/` | CSV reader and MySQL connection |
| `model/` | DTO and data repository (SQL queries) |
| `controller/` | Flask routes, forms and the Dash dashboard |
| `view/` | Jinja templates (base, add, edit, result) |
| `test/` | Unit tests |
| `data/` | Source CSV data set |

## Run it

1. Install Python 3.10+ and MySQL, and create a database for the app.
2. Install the dependencies: `pip install flask flask-bootstrap flask-wtf mysql-connector-python dash pandas`
3. Update the connection settings in `Persistence/db_connection.py`.
4. Start the app from the `controller` folder: `python main.py`

## Author

**Amin Nekouei** · [LinkedIn](https://www.linkedin.com/in/amin-nekouei) · [GitHub](https://github.com/Amin-nekouei)
