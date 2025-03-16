# import pytest
# import os
# from model.data_repository import records
# from model.dto import DTO
#
#
# @pytest.fixture
# def setup_test_data():
#     """Fixture to create mock data and a Csv_writer instance"""
#     records.clear()  # Clear previous records
#
#     dto1 = DTO()
#     dto1._region = "East"
#     dto1._district = "Central"
#     dto1._license_number = "12345"
#     dto1._facility_name = "Happy Kids"
#     dto1._facility_type = "Daycare"
#     dto1._facility_address_1 = "123 Street"
#     dto1._facility_address_2 = ""
#     dto1._facility_address_3 = "City"
#     dto1._max_number_of_children = 50
#     dto1._max_number_of_infants = 10
#     dto1.max_number_of_school_age_children = 10
#     dto1._max_number_of_preschool_aged_children = 30
#     dto1._language_of_service = "English"
#     dto1._operator_id = "2001"
#     dto1._designated_facility = 1
#
#     dto2 = DTO()
#     dto2._region = "West"
#     dto2._district = "North"
#     dto2._license_number = "67890"
#     dto2._facility_name = "Little Stars"
#     dto2._facility_type = "Preschool"
#     dto2._facility_address_1 = "456 Avenue"
#     dto2._facility_address_2 = ""
#     dto2._facility_address_3 = "Town"
#     dto2._max_number_of_children = 40
#     dto2._max_number_of_infants = 5
#     dto2.max_number_of_school_age_children = 15
#     dto2._max_number_of_preschool_aged_children = 20
#     dto2._language_of_service = "French"
#     dto2._operator_id = "2002"
#     dto2._designated_facility = 0
#
#     records.append(dto1)
#     records.append(dto2)
#
#     writer.file_name = "test_output.csv"  # Set test file name
#
#     return writer
#
#
# def test_write_to_csv(setup_test_data):
#     """Test if the write method correctly saves data to a CSV file"""
#     writer = setup_test_data
#     writer.write()
#
#     # Verify file was created
#     assert os.path.exists(writer.file_name)
#
#     # Read and verify file content
#     with open(writer.file_name, "r", encoding="utf-8") as file:
#         lines = file.readlines()
#         assert len(lines) == 3  # 2 records + 1 initial newline from f-string
#
#         # Verify first record
#         assert "East,Central,12345,Happy Kids,Daycare,123 Street,,City,50,10,10,30,English,2001,1" in lines[1]
#
#         # Verify second record
#         assert "West,North,67890,Little Stars,Preschool,456 Avenue,,Town,40,5,15,20,French,2002,0" in lines[2]
#
#
