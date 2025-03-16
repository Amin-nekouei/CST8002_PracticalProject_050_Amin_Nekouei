import pandas

from Persistence.db_connection import DatabaseConnection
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
        self.db_conn = DatabaseConnection()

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
        self.db_conn.create_table()
        self.db_conn.truncate()
        """
        Iterates through the DataFrame rows, converts each row into a DTO object,
        and appends it to the global records list.

        Raises:
            KeyError: If a required column is missing in the dataset.
        """
        if self.data is None:
            print("No data loaded. Please use the `data_reader` method first.")
            return
        self.data = self.data.where(pandas.notnull(self.data), None)

        for index, row in self.data.iterrows():
            self.db_conn.insert_facility(
                region=row['Region'],
                district=row['District'],
                license_number=row['License-Number'],
                facility_name=row['Facility-Name'],
                facility_type=row['Facility-Type'],
                address_1=row['Facility-Address-1'],
                address_2=row['Facility-Address-2'],
                address_3=row['Facility-Address-3'],
                max_children=row['Max-Number-of-Children'],
                max_infants=row['Max-Number-of-Infants'],
                max_preschool=row['Max-Number-of-Preschool-Aged-Children'],
                max_school_age=row['Max-Number-of-School-Age-Children'],
                language=row['Language-of-Service'],
                operator_id=row['Operator-Id'],
                designated=row['Designated-Facility']
            )

        print("Data Loaded Successfully.")
