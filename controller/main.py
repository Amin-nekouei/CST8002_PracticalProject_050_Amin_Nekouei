from flask_bootstrap import Bootstrap5
from flask import Flask, render_template, request
from model.csv_reader import Csv_Reader
from model.csv_writer import Csv_writer

from model.data_repository import records
from model.dto import DTO


"""
File name: [main.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman
"""

app = Flask(__name__,template_folder="../templates")
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

# Create instances of CSV reader and writer
original_file = Csv_Reader()
new_file = Csv_writer()


# Load data from the CSV file
# Load the data into the repository
def data_reload():
    original_file.data_reader("../data/Licensed_Early_Learning_and_Childcare_Facilities.csv")  # Read the data from the CSV file
    original_file.data_loader()

def writing_data():
    """Writes the updated records to the CSV file."""
    new_file.write()

def creating_id():
    """Assigns a unique ID to each record in the dataset."""
    id = 0
    for dto in records:
        id +=1
        dto.id = id

# Initialize records and assign unique IDs
data_reload()
creating_id()
writing_data()

# Number of records to display per page
number_of_raws=10
display_records = records # Holds all records for rendering

@app.route('/')
def home():
    """Renders the homepage displaying the first set of records."""
    return render_template('result.html',
                           records=display_records[:number_of_raws],
                           disable_next_button=(number_of_raws > 90),
                           disable_back_button=(number_of_raws < 9))
@app.route('/reload')
def reload():
    """Resets the number of displayed records to the default."""
    data_reload()
    global number_of_raws
    number_of_raws = 10
    return render_template('result.html',
        @ app.route('/next')

        @ app.route('/next')

def next():
    """Handles pagination to show the next set of records."""
    global number_of_raws
    start_index = number_of_raws
    end_index = number_of_raws + 10
    number_of_raws = end_index  # Update the global variable
    disable_next_button = number_of_raws > 90
    disable_back_button = number_of_raws < 9
    return render_template('result.html',
                           records=display_records[start_index:end_index],
                           disable_next_button=disable_next_button,
                           disable_back_button=disable_back_button)

@app.route('/back')
def back():
    """Handles pagination to show the previous set of records."""
    global number_of_raws
    end_index = number_of_raws
    start_index = number_of_raws - 10
    number_of_raws = start_index  # Update the global variable
    disable_next_button = number_of_raws > 90
    disable_back_button = number_of_raws < 9
    return render_template('result.html',
                           records=display_records[start_index:end_index],
                           disable_next_button=disable_next_button,
                           disable_back_button=disable_back_button)
if __name__ == '__main__':
    """Runs the Flask web application."""
    app.run(debug=True, use_reloader=False)


