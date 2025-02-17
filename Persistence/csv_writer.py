import uuid

from model.data_repository import records


class Csv_writer:
    """
       A class responsible for writing childcare facility records to a CSV file.

       Attributes:
           file_name (str): The name of the generated CSV file with a unique identifier.
       """

    def __init__(self):
        """
                Initializes a new Csv_writer instance with a unique CSV file name.
                """
        self.file_name = f"../data/{uuid.uuid4()}.csv"


    def write(self):
        """
        Writes the records stored in the `records` list to the CSV file.

        Each record is written as a new line with comma-separated values.
        The data includes information such as region, district, facility details, and capacity.
        """
        with open(self.file_name, mode="w", encoding='utf-8') as csv_file:
            for dto in records:
                csv_file.write(f"\n{dto._region},"
                           f"{dto._district},"
                           f"{dto._license_number},"
                           f"{dto._facility_name},"
                           f"{dto._facility_type},"
                           f"{dto._facility_address_1},"
                           f"{dto._facility_address_2},"
                           f"{dto._facility_address_3},"
                           f"{dto._max_number_of_children},"
                           f"{dto._max_number_of_infants},"
                           f"{dto.max_number_of_school_age_children},"
                           f"{dto._max_number_of_preschool_aged_children},"
                           f"{dto._language_of_service},"
                           f"{dto._operator_id},"
                           f"{dto._designated_facility},")



