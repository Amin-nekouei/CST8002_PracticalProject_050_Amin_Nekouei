import pandas

from model.data_repository import records
from model.dto import DTO

"""
File name: [csv_reader.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman
"""
class Csv_Reader:
    """
    Csv_Reader class for handling CSV files, reading their data, and converting
    the data into DTO objects for further processing.

    Attributes:
        data (DataFrame): Stores the DataFrame loaded from the CSV file.
    """

    def __init__(self):
        """
        Initializes the Csv_Reader class, ensuring any previous records are cleaned up.
        """
        self.data = None
        self.data_cleaner()

    def data_cleaner(self):
        """
        Clears the global records list to clean up any previous data.
        """
        records.clear()
        print("Previous data cleaned up.")

    def data_reader(self, file_path: str) -> None:
        """
        Reads a CSV file and loads its content into a pandas DataFrame.

        Args:
            file_path (str): The file path of the CSV file to read.

        Exceptions:
            FileNotFoundError: Raised if the file does not exist.
            pandas.errors.EmptyDataError: Raised if the file is empty.
            Exception: Catches any other unexpected errors.
        """
        try:
            data = pandas.read_csv(file_path)
            print(f"File successfully read: {file_path}")
            self.data = pandas.DataFrame(data)
        except FileNotFoundError:
            print(f"Error: The file '{file_path}' was not found.")
        except pandas.errors.EmptyDataError:
            print("Error: The file is empty.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def data_loader(self):
        """
        Iterates through the DataFrame rows, converts each row into a DTO object,
        and appends it to the global records list.

        Raises:
            KeyError: If a required column is missing in the dataset.
        """
        if self.data is None:
            print("No data loaded. Please use the `data_reader` method first.")
            return
        id = 0

        for index, row in self.data.iterrows():
            if index <100:
                dto = DTO()
                dto.region = row['Region']
                dto.district = row['District']
                dto.license_number = row['License-Number']
                dto.facility_name = row['Facility-Name']
                dto.facility_type = row['Facility-Type']
                dto.facility_address_1 = row['Facility-Address-1']
                dto.facility_address_2 = row['Facility-Address-2']
                dto.facility_address_3 = row['Facility-Address-3']
                dto.max_number_of_children = row['Max-Number-of-Children']
                dto.max_number_of_infants = row['Max-Number-of-Infants']
                dto.max_number_of_preschool_aged_children = row['Max-Number-of-Preschool-Aged-Children']
                dto.max_number_of_school_age_children = row['Max-Number-of-School-Age-Children']
                dto.language_of_service = row['Language-of-Service']
                dto.operator_id = row['Operator-Id']
                dto.designated_facility = row['Designated-Facility']
                records.append(dto)

        print("Data Loaded Successfully.")
