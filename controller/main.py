from flask_bootstrap import Bootstrap5
from flask import Flask, render_template, request
from model.csv_reader import Csv_Reader
from model.csv_writer import Csv_writer
from model.data_repository import records
from model.dto import DTO
from form import Form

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

print("Developed By Amin Nekouei")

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
data_reload()
# Initialize records and assign unique IDs
writing_data()
creating_id()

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
                           records=display_records[:number_of_raws])
@app.route('/next')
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
@app.route('/add', methods=["GET", "POST"])
def add():
    """Handles adding new records through a form submission."""
    form = Form()
    if form.validate_on_submit():
        new_dto = DTO()

        # Assign form data to DTO fields
        new_dto._region = form.region.data
        new_dto._district = form.district.data
        new_dto._license_number = form.license_number.data
        new_dto._facility_name = form.facility_name.data
        new_dto._facility_type = form.facility_type.data
        new_dto._facility_address_1 = form.facility_address_1.data
        new_dto._facility_address_2 = form.facility_address_2.data
        new_dto._facility_address_3 = form.facility_address_3.data
        new_dto._max_number_of_children = form.max_number_of_children.data
        new_dto._max_number_of_infants = form.max_number_of_infants.data
        new_dto._max_number_of_preschool_aged_children = form.max_number_of_preschool_aged_children.data
        new_dto._max_number_of_school_age_children = form.max_number_of_school_age_children.data
        new_dto._language_of_service = form.language_of_service.data
        new_dto._operator_id = form.operator_id.data
        new_dto._designated_facility = int(form.designated_facility.data)

        # Add new record at the beginning and reassign IDs
        records.insert(0, new_dto)
        creating_id()
        writing_data()

        return render_template('result.html',
                               records=records[:number_of_raws],
                               disable_next_button=(number_of_raws > 90),
                               disable_back_button=(number_of_raws < 9))
    return render_template('add.html', form=form)



@app.route('/edit/<int:record_id>', methods=['GET', 'POST'])
def edit(record_id):
    """Handles editing an existing record identified by record_id."""
    form = Form()
    dto = records[record_id-1]
    if request.method == 'GET':
        # Pre-fill form with existing data
        form.region.data = dto._region
        form.district.data = dto._district
        form.license_number.data = dto._license_number
        form.facility_name.data = dto._facility_name
        form.facility_type.data = dto._facility_type
        form.facility_address_1.data = dto._facility_address_1
        form.facility_address_2.data = dto._facility_address_2
        form.facility_address_3.data = dto._facility_address_3
        form.max_number_of_children.data = dto._max_number_of_children
        form.max_number_of_infants.data = dto._max_number_of_infants
        form.max_number_of_preschool_aged_children.data = dto._max_number_of_preschool_aged_children
        form.max_number_of_school_age_children.data = dto._max_number_of_school_age_children
        form.language_of_service.data = dto._language_of_service
        form.operator_id.data = dto._operator_id
        form.designated_facility.data = dto._designated_facility


    if form.validate_on_submit():
        # Update record details
        dto._region = form.region.data
        dto._district = form.district.data
        dto._license_number = form.license_number.data
        dto._facility_name = form.facility_name.data
        dto._facility_type = form.facility_type.data
        dto._facility_address_1 = form.facility_address_1.data
        dto._facility_address_2 = form.facility_address_2.data
        dto._facility_address_3 = form.facility_address_3.data
        dto._max_number_of_children = form.max_number_of_children.data
        dto._max_number_of_infants = form.max_number_of_infants.data
        dto._max_number_of_preschool_aged_children = form.max_number_of_preschool_aged_children.data
        dto._max_number_of_school_age_children = form.max_number_of_school_age_children.data
        dto._language_of_service = form.language_of_service.data
        dto._operator_id = form.operator_id.data
        dto._designated_facility = int(form.designated_facility.data)

        # Save changes
        records[record_id - 1] = dto
        new_file.write()

        return render_template('result.html',
                               records=records[:number_of_raws],
                               disable_next_button=(number_of_raws > 90),
                               disable_back_button=(number_of_raws < 9))
    return render_template('edit.html', form=form)

@app.route('/delete/<int:record_id>', methods=['GET', 'POST'])
def delete(record_id):
    """Runs the Flask application in debug mode."""
    global number_of_raws
    global display_records
    #Deleting the choosen record
    del records[record_id-1]

    # rewrite the csv file and recreate the ids
    new_file.write()
    creating_id()

    end_index = number_of_raws
    start_index = number_of_raws - 10
    number_of_raws = end_index  # Update the global variable
    disable_next_button = number_of_raws > 90
    disable_back_button = number_of_raws < 9
    return render_template('result.html',
                           records=display_records[start_index:end_index],
                           disable_next_button=disable_next_button,
                           disable_back_button=disable_back_button)
if __name__ == '__main__':
    """Runs the Flask web application."""
    app.run(debug=True, use_reloader=False)


