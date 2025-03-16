import pytest
from Persistence.db_connection import DatabaseConnection

@pytest.fixture
def db():
    # Create a test database connection
    db_conn = DatabaseConnection()
    db_conn.create_table()
    db_conn.truncate()  # Clean table before test
    yield db_conn
    db_conn.truncate()  # Clean table after test
    db_conn.close()

def test_insert_and_read_facility(db):
    # Insert test data
    db.insert_facility(
        region="Test Region",
        district="Test District",
        license_number="99999",
        facility_name="Test Facility",
        facility_type="Daycare",
        address_1="123 Test Street",
        address_2="",
        address_3="Test City",
        max_children=30,
        max_infants=5,
        max_preschool=10,
        max_school_age=15,
        language="English",
        operator_id=1001,
        designated=1
    )

    # Read all facilities
    rows = db.read_facilities()

    # Assertions
    assert len(rows) == 1  # Should have exactly 1 row inserted
    assert rows[0][1] == "Test Region"
    assert rows[0][4] == "Test Facility"
    assert rows[0][13] == "English"
    assert rows[0][14] == 1001
