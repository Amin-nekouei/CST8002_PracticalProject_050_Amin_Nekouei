"""
File name: [data_repository.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman

This module contains a global variable `records` used to store DTO objects.
The `records` list serves as a data repository, where all records
are stored during the runtime of the application.

Attributes:
    records (list): A list to store DTO objects, each representing a record
    parsed from the database.
"""

from Persistence.db_connection import DatabaseConnection
from model.dto import DTO


class DataRepository:
    """
    A repository class for storing and managing facility records.

    Attributes:
        records (list): A list to store DTO objects parsed from the database.
        db_conn (DatabaseConnection): The database connection instance.
    """

    def __init__(self, conn):
        """
        Initializes the DataRepository with an empty records list and a database connection.

        Args:
            conn (DatabaseConnection): An instance of the database connection.
        """
        self.records = []
        self.db_conn = conn

    def readall(self):
        """
        Reads all facility records from the database, converts them into DTO objects,
        and stores them in the `records` list.

        Clears any existing records before loading new ones.
        """
        self.records.clear()
        rows = self.db_conn.read_facilities()
        for row in rows:
            dto = DTO()
            dto.id = row[0]
            dto.region = row[1]
            dto.district = row[2]
            dto.license_number = row[3]
            dto.facility_name = row[4]
            dto.facility_type = row[5]
            dto.facility_address_1 = row[6]
            dto.facility_address_2 = row[7]
            dto.facility_address_3 = row[8]
            dto.max_number_of_children = row[9]
            dto.max_number_of_infants = row[10]
            dto.max_number_of_preschool_aged_children = row[11]
            dto.max_number_of_school_age_children = row[12]
            dto.language_of_service = row[13]
            dto.operator_id = row[14]
            dto.designated_facility = row[15]
            self.records.append(dto)
        print(self.records[0])
