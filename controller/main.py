from flask_bootstrap import Bootstrap5
from flask import Flask, render_template, request
from Persistence.csv_reader import Csv_Reader

from Persistence.db_connection import DatabaseConnection
from controller.dashboard import Dashboard
from model.data_repository import DataRepository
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

app = Flask(__name__,template_folder="../view")
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

# Create instances of CSV reader and writer
original_file = Csv_Reader()
db_conn = DatabaseConnection()
data_repo = DataRepository(db_conn)

print("Developed By Amin Nekouei")

# Load data from the CSV file
# Load the data into the repository

original_file.data_reader("../data/Licensed_Early_Learning_and_Childcare_Facilities.csv")  # Read the data from the CSV file
original_file.data_loader()

data_repo.readall()
# Initialize records and assign unique IDs
records = data_repo.records[:100]
# Number of records to display per page
number_of_raws=10
display_records = records # Holds all records for rendering
def get_sort_value_multiple(record, sort_by_list):
    sort_values = []
    for sort_field in sort_by_list:
        value = getattr(record, f'_{sort_field}', '')
        sort_values.append(value)
    return tuple(sort_values)

# After data is loaded
Dashboard(app, data_repo.records)

@app.route('/')
def home():
    sort_by = request.args.get('sort_by', '')
    order = request.args.get('order', '')

    records_to_show = display_records[:100]

    # Initialize default empty sort lists to avoid UnboundLocalError
    sort_fields = []
    sort_orders = []

    if sort_by:
        sort_fields = [s for s in sort_by.split(',') if s.strip()]
        sort_orders = order.split(',')

        # Match number of orders with number of fields
        if len(sort_fields) != len(sort_orders):
            sort_orders = ['asc'] * len(sort_fields)

        # Define a helper function to get attribute by field name
        def get_sort_value(record, field_name):
            attr_name = f'_{field_name}'
            return getattr(record, attr_name, '')

        # Apply stable sort for multiple fields (from last to first)
        for i in range(len(sort_fields) - 1, -1, -1):
            field = sort_fields[i]
            ord_ = sort_orders[i]
            reverse = ord_ == 'desc'
            try:
                records_to_show = sorted(records_to_show, key=lambda r: get_sort_value(r, field), reverse=reverse)
            except Exception:
                continue

    return render_template('result.html',
                           records=records_to_show[:number_of_raws],
                           disable_next_button=(number_of_raws > 90),
                           disable_back_button=(number_of_raws < 9),
                           sort_by=','.join(sort_fields),
                           order=','.join(sort_orders))

@app.route('/reload')
def reload():
    """Resets the number of displayed records to the default."""

    global number_of_raws
    global display_records
    global records
    data_repo.readall()
    records= data_repo.records
    display_records=records[:100]
    number_of_raws = 10
    return render_template('result.html',
                           records=display_records[:number_of_raws],
                           disable_next_button=(number_of_raws > 90),
                           disable_back_button=(number_of_raws < 9))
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
    global records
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
        db_conn.insert_facility(
            new_dto._region,
            new_dto._district,
            new_dto._license_number,
            new_dto._facility_name,
            new_dto._facility_type,
            new_dto._facility_address_1,
            new_dto._facility_address_2,
            new_dto._facility_address_3,
            new_dto._max_number_of_children,
            new_dto._max_number_of_infants,
            new_dto._max_number_of_preschool_aged_children,
            new_dto._max_number_of_school_age_children,
            new_dto._language_of_service,
            new_dto._operator_id,
            new_dto._designated_facility

        )
        data_repo.readall()
        records = data_repo.records


        return render_template('result.html',
                               records=data_repo.records[:number_of_raws],
                               disable_next_button=(number_of_raws > 90),
                               disable_back_button=(number_of_raws < 9))
    return render_template('add.html', form=form)



from flask import redirect, url_for

@app.route('/edit/<int:record_id>', methods=['GET', 'POST'])
def Zedit(record_id):
    global records
    global display_records
    form = Form()
    dto = db_conn.read_by_id(record_id)
    if dto is None:
        return "Record not found", 404

    if request.method == 'GET':
        # Pre-fill form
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
        db_conn.update_facility(
            dto.id,
            dto._region,
            dto._district,
            dto._license_number,
            dto._facility_name,
            dto._facility_type,
            dto._facility_address_1,
            dto._facility_address_2,
            dto._facility_address_3,
            dto._max_number_of_children,
            dto._max_number_of_infants,
            dto._max_number_of_preschool_aged_children,
            dto._max_number_of_school_age_children,
            dto._language_of_service,
            dto._operator_id,
            dto._designated_facility
        )

        # IMPORTANT: Reload updated records!
        data_repo.readall()
        records = data_repo.records
        display_records = records[:100]

        return redirect(url_for('home'))

    return render_template('edit.html', form=form)

@app.route('/delete/<int:record_id>', methods=['GET', 'POST'])
def delete(record_id):
    """Runs the Flask application in debug mode."""
    global number_of_raws
    global display_records
    global records
    #Deleting the choosen record
    db_conn.delete_facility(record_id)
    data_repo.readall()
    records = data_repo.records
    display_records = records[:100]
    # rewrite the csv file and recreate the ids
    end_index = number_of_raws
    start_index = number_of_raws - 10
    number_of_raws = end_index  # Update the global variable
    disable_next_button = number_of_raws > 90
    disable_back_button = number_of_raws < 9
    return render_template('result.html',
                           records=display_records[start_index:end_index],
                           disable_next_button=disable_next_button,
                           disable_back_button=disable_back_button)
@app.route('/search')
def search_dropdown():
    field = request.args.get('field')
    query = request.args.get('query', '').lower()

    if not field or not query:
        return redirect(url_for('home'))

    # Map dropdown field names to DTO attributes
    field_map = {
        "region": "_region",
        "district": "_district",
        "facility_name": "_facility_name",
        "facility_type": "_facility_type",
        "address": "address_combined",  # Special case
        "language_of_service": "_language_of_service",
        "operator_id": "_operator_id"
    }

    attr = field_map.get(field)

    if not attr:
        return redirect(url_for('home'))

    if attr == "address_combined":
        filtered_records = [
            record for record in data_repo.records
            if query in f"{record._facility_address_1} {record._facility_address_2} {record._facility_address_3}".lower()
        ]
    else:
        filtered_records = [
            record for record in data_repo.records
            if query in str(getattr(record, attr, '')).lower()
        ]

    return render_template('result.html',
                           records=filtered_records,
                           disable_next_button=True,
                           disable_back_button=True)


if __name__ == '__main__':
    """Runs the Flask web application."""
    app.run(debug=True, use_reloader=False)


