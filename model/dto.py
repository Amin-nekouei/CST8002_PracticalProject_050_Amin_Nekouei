"""
File name: [dto.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman
"""
class DTO:
    """
    Data Transfer Object (DTO) class that holds information about a facility.
    This class is used to encapsulate data for transferring between different parts of the application.

    Attributes:
        _region (str): The region where the facility is located.
        _district (str): The district where the facility is located.
        _license_number (str): The facility's license number.
        _facility_name (str): The name of the facility.
        _facility_type (str): The type of the facility.
        _facility_address_1 (str): The primary address of the facility.
        _facility_address_2 (str): Additional address details (if any).
        _facility_address_3 (str): Additional address details (if any).
        _max_number_of_children (int): Maximum number of children allowed in the facility.
        _max_number_of_infants (int): Maximum number of infants allowed in the facility.
        _max_number_of_preschool_aged_children (int): Maximum number of preschool-aged children.
        _max_number_of_school_age_children (int): Maximum number of school-aged children.
        _language_of_service (str): The language of service provided by the facility.
        _operator_id (int): The unique ID of the operator managing the facility.
        _designated_facility (bool): Whether the facility is designated or not.
    """

    def __init__(self):
        """
        Initializes all attributes of the DTO class to None.
        """
        self._id = None
        self._region = None
        self._district = None
        self._license_number = None
        self._facility_name = None
        self._facility_type = None
        self._facility_address_1 = None
        self._facility_address_2 = None
        self._facility_address_3 = None
        self._max_number_of_children = None
        self._max_number_of_infants = None
        self._max_number_of_preschool_aged_children = None
        self._max_number_of_school_age_children = None
        self._language_of_service = None
        self._operator_id = None
        self._designated_facility = None

    @property
    def id(self):
        """
        Gets the id of the facility.

        Returns:
            int: The region of the facility.
        """
        return self._id

    @id.setter
    def id(self, id):
        self._id = id

    @property
    def region(self):
        """
        Gets the region of the facility.

        Returns:
            str: The region of the facility.
        """
        return self._region

    @region.setter
    def region(self, region):
        """
        Sets the region of the facility.

        Args:
            region (str): The region of the facility.
        """
        self._region = region

    @property
    def district(self):
        """
        Gets the district of the facility.

        Returns:
            str: The district of the facility.
        """
        return self._district

    @district.setter
    def district(self, district):
        """
        Sets the district of the facility.

        Args:
            district (str): The district of the facility.
        """
        self._district = district

    @property
    def license_number(self):
        """
        Gets the license number of the facility.

        Returns:
            str: The license number of the facility.
        """
        return self._license_number

    @license_number.setter
    def license_number(self, license_number):
        """
        Sets the license number of the facility.

        Args:
            license_number (str): The license number of the facility.
        """
        self._license_number = license_number

    @property
    def facility_name(self):
        """
        Gets the name of the facility.

        Returns:
            str: The name of the facility.
        """
        return self._facility_name

    @facility_name.setter
    def facility_name(self, facility_name):
        """
        Sets the name of the facility.

        Args:
            facility_name (str): The name of the facility.
        """
        self._facility_name = facility_name

    @property
    def facility_type(self):
        """
        Gets the type of the facility.

        Returns:
            str: The type of the facility.
        """
        return self._facility_type

    @facility_type.setter
    def facility_type(self, facility_type):
        """
        Sets the type of the facility.

        Args:
            facility_type (str): The type of the facility.
        """
        self._facility_type = facility_type

    @property
    def facility_address_1(self):
        """
        Gets the primary address of the facility.

        Returns:
            str: The primary address of the facility.
        """
        return self._facility_address_1

    @facility_address_1.setter
    def facility_address_1(self, address_1):
        """
        Sets the primary address of the facility.

        Args:
            address_1 (str): The primary address of the facility.
        """
        self._facility_address_1 = address_1

    @property
    def facility_address_2(self):
        """
        Gets the secondary address of the facility.

        Returns:
            str: The secondary address of the facility.
        """
        return self._facility_address_2

    @facility_address_2.setter
    def facility_address_2(self, address_2):
        """
        Sets the secondary address of the facility.

        Args:
            address_2 (str): The secondary address of the facility.
        """
        self._facility_address_2 = address_2

    @property
    def facility_address_3(self):
        """
        Gets the tertiary address of the facility.

        Returns:
            str: The tertiary address of the facility.
        """
        return self._facility_address_3

    @facility_address_3.setter
    def facility_address_3(self, address_3):
        """
        Sets the tertiary address of the facility.

        Args:
            address_3 (str): The tertiary address of the facility.
        """
        self._facility_address_3 = address_3

    @property
    def max_number_of_children(self):
        """
        Gets the maximum number of children allowed in the facility.

        Returns:
            int: The maximum number of children.
        """
        return self._max_number_of_children

    @max_number_of_children.setter
    def max_number_of_children(self, max_children):
        """
        Sets the maximum number of children allowed in the facility.

        Args:
            max_children (int): The maximum number of children.
        """
        self._max_number_of_children = max_children

    @property
    def max_number_of_infants(self):
        """
        Gets the maximum number of infants allowed in the facility.

        Returns:
            int: The maximum number of infants.
        """
        return self._max_number_of_infants

    @max_number_of_infants.setter
    def max_number_of_infants(self, max_infants):
        """
        Sets the maximum number of infants allowed in the facility.

        Args:
            max_infants (int): The maximum number of infants.
        """
        self._max_number_of_infants = max_infants

    @property
    def max_number_of_preschool_aged_children(self):
        """
        Gets the maximum number of preschool-aged children allowed in the facility.

        Returns:
            int: The maximum number of preschool-aged children.
        """
        return self._max_number_of_preschool_aged_children

    @max_number_of_preschool_aged_children.setter
    def max_number_of_preschool_aged_children(self, max_preschool):
        """
        Sets the maximum number of preschool-aged children allowed in the facility.

        Args:
            max_preschool (int): The maximum number of preschool-aged children.
        """
        self._max_number_of_preschool_aged_children = max_preschool

    @property
    def max_number_of_school_age_children(self):
        """
        Gets the maximum number of school-aged children allowed in the facility.

        Returns:
            int: The maximum number of school-aged children.
        """
        return self._max_number_of_school_age_children

    @max_number_of_school_age_children.setter
    def max_number_of_school_age_children(self, max_school_age):
        """
        Sets the maximum number of school-aged children allowed in the facility.

        Args:
            max_school_age (int): The maximum number of school-aged children.
        """
        self._max_number_of_school_age_children = max_school_age

    @property
    def language_of_service(self):
        """
        Gets the language of service provided by the facility.

        Returns:
            str: The language of service.
        """
        return self._language_of_service

    @language_of_service.setter
    def language_of_service(self, language):
        """
        Sets the language of service provided by the facility.

        Args:
            language (str): The language of service.
        """
        self._language_of_service = language

    @property
    def operator_id(self):
        """
        Gets the operator ID of the facility.

        Returns:
            int: The operator ID.
        """
        return self._operator_id

    @operator_id.setter
    def operator_id(self, operator_id):
        """
        Sets the operator ID of the facility.

        Args:
            operator_id (int): The operator ID.
        """
        self._operator_id = operator_id

    @property
    def designated_facility(self):
        """
        Gets whether the facility is designated.

        Returns:
            bool: True if the facility is designated, False otherwise.
        """
        return self._designated_facility

    @designated_facility.setter
    def designated_facility(self, designated_facility):
        """
        Sets whether the facility is designated.

        Args:
            designated_facility (bool): True if the facility is designated, False otherwise.
        """
        self._designated_facility = designated_facility
