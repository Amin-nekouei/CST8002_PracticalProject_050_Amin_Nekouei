from csv_reader import Csv_Reader
from data_repository import records
"""
File name: [main.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman
"""
# Create a new Csv_Reader instance to read and load data
new_file = Csv_Reader()

# Load data from the CSV file
new_file.data_reader("Licensed_Early_Learning_and_Childcare_Facilities.csv")  # Read the data from the CSV file
new_file.data_loader()  # Load the data into the repository

# Iterate over each DTO (Data Transfer Object) in the records and print the information
for dto in records:
    """
    Iterates over each DTO object in the records list and prints its attributes.
    The attributes printed include information about the region, district, facility name, 
    address, capacity, language of service, and whether it is a designated facility.
    """
    print(f"Region: {dto.region}, District: {dto.district}, License Number: {dto.license_number}, "
          f"Facility Name: {dto.facility_name}, Facility Type: {dto.facility_type}, "
          f"Address: {dto.facility_address_1} {dto.facility_address_2} {dto.facility_address_3}, "
          f"Max Children: {dto.max_number_of_children}, Max Infants: {dto.max_number_of_infants}, "
          f"Max Preschool-Aged Children: {dto.max_number_of_preschool_aged_children}, "
          f"Max School-Aged Children: {dto.max_number_of_school_age_children}, "
          f"Language of Service: {dto.language_of_service}, Operator ID: {dto.operator_id}, "
          f"Designated Facility: {dto.designated_facility}")

print("Developed By Amin Nekouei")