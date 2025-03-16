
import mysql.connector

from model.dto import DTO


class DatabaseConnection:
    def __init__(self):
        """
        Initialize connection to MySQL database.
        """
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="9959",
            database="facility_db"
        )
        self.cursor = self.conn.cursor()

    def create_table(self):
        """
        Creates the facilities table if it doesn't exist.
        """
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS facilities (
            id INT PRIMARY KEY AUTO_INCREMENT,
            region VARCHAR(100),
            district VARCHAR(100),
            license_number VARCHAR(50),
            facility_name VARCHAR(255),
            facility_type VARCHAR(100),
            facility_address_1 VARCHAR(255),
            facility_address_2 VARCHAR(255),
            facility_address_3 VARCHAR(255),
            max_number_of_children INT,
            max_number_of_infants INT,
            max_number_of_preschool_aged_children INT,
            max_number_of_school_age_children INT,
            language_of_service VARCHAR(100),
            operator_id INT,
            designated_facility BOOLEAN
        )
        ''')
        self.conn.commit()

    def insert_dto(self,dto):
        """
        Inserts a facility's data.
        """
        query = '''
        INSERT INTO facilities (
            region, district, license_number, facility_name, facility_type,
            facility_address_1, facility_address_2, facility_address_3,
            max_number_of_children, max_number_of_infants, max_number_of_preschool_aged_children,
            max_number_of_school_age_children, language_of_service, operator_id, designated_facility
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        '''
        values = (dto.region, dto.district, dto.license_number, dto.facility_name, dto.facility_type,
                  dto.address_1, dto.address_2, dto.address_3, dto.max_children, dto.max_infants,
                  dto.max_preschool, dto.max_school_age, dto.language, dto.operator_id, dto.designated)

        self.cursor.execute(query, values)
        self.conn.commit()

    def insert_facility(self, region, district, license_number, facility_name, facility_type,
                        address_1, address_2, address_3, max_children, max_infants,
                        max_preschool, max_school_age, language, operator_id, designated):
        """
        Inserts a facility's data.
        """
        query = '''
        INSERT INTO facilities (
            region, district, license_number, facility_name, facility_type,
            facility_address_1, facility_address_2, facility_address_3,
            max_number_of_children, max_number_of_infants, max_number_of_preschool_aged_children,
            max_number_of_school_age_children, language_of_service, operator_id, designated_facility
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        '''
        values = (region, district, license_number, facility_name, facility_type,
                  address_1, address_2, address_3, max_children, max_infants,
                  max_preschool, max_school_age, language, operator_id, designated)

        self.cursor.execute(query, values)
        self.conn.commit()

    def read_facilities(self):
        """
        Reads all facilities.
        """
        self.cursor.execute("SELECT * FROM facilities ORDER BY id DESC;")
        return self.cursor.fetchall()

    def read_by_id(self, facility_id):
        query = "SELECT * FROM facilities WHERE id = %s"
        self.cursor.execute(query, (facility_id,))
        row = self.cursor.fetchone()  # Get one row

        if row:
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
            return dto  # ✅ Return DTO object
        else:
            return None

    def update_facility(self, facility_id, region, district, license_number, facility_name, facility_type,
                        address_1, address_2, address_3, max_children, max_infants, max_preschool,
                        max_school_age, language, operator_id, designated):
        query = '''
        UPDATE facilities
        SET region = %s, district = %s, license_number = %s, facility_name = %s, facility_type = %s,
            facility_address_1 = %s, facility_address_2 = %s, facility_address_3 = %s,
            max_number_of_children = %s, max_number_of_infants = %s, 
            max_number_of_preschool_aged_children = %s, max_number_of_school_age_children = %s,
            language_of_service = %s, operator_id = %s, designated_facility = %s
        WHERE id = %s
        '''
        values = (region, district, license_number, facility_name, facility_type, address_1, address_2, address_3,
                  max_children, max_infants, max_preschool, max_school_age, language, operator_id, designated,
                  facility_id)
        self.cursor.execute(query, values)
        self.conn.commit()

    def delete_facility(self, facility_id):
        """
        Deletes a facility by ID.
        """
        query = "DELETE FROM facilities WHERE id = %s"
        self.cursor.execute(query, (facility_id,))
        self.conn.commit()
    def truncate(self):
        query = "TRUNCATE TABLE facilities"
        self.cursor.execute(query)
        self.conn.commit()

    def close(self):
        """
        Closes the database connection.
        """
        self.conn.close()
