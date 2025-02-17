from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField,validators,SelectField
from wtforms.fields.numeric import IntegerField
from wtforms.fields.simple import BooleanField
from wtforms.validators import *
"""
File name: [form.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman
"""


class Form(FlaskForm):
    """
        A FlaskForm subclass representing the input form for adding or editing childcare facility records.

        Attributes:
            region (StringField): The geographical region of the facility (Required).
            district (StringField): The district where the facility is located (Required).
            license_number (IntegerField): The unique license number assigned to the facility (Required).
            facility_name (StringField): The name of the childcare facility (Required).
            facility_type (StringField): The type/category of the facility (Required).
            facility_address_1 (StringField): The primary address line of the facility (Required).
            facility_address_2 (StringField): The secondary address line (Optional).
            facility_address_3 (StringField): The tertiary address line (Optional).
            max_number_of_children (IntegerField): The maximum number of children the facility can accommodate.
            max_number_of_infants (IntegerField): The maximum number of infants allowed in the facility.
            max_number_of_preschool_aged_children (IntegerField): The maximum number of preschool-aged children allowed.
            max_number_of_school_age_children (IntegerField): The maximum number of school-aged children allowed.
            language_of_service (StringField): The primary language of service offered (Required).
            operator_id (IntegerField): The unique identifier of the operator managing the facility (Required).
            designated_facility (BooleanField): Indicates whether the facility is designated for special purposes.
            submit (SubmitField): The form submission button.
        """

    region = StringField(label="Region", validators=[DataRequired()])
    district = StringField(label="District", validators=[DataRequired()])
    license_number = IntegerField(label="License Number", validators=[DataRequired()])
    facility_name = StringField(label="Facility Name", validators=[DataRequired()])
    facility_type = StringField(label="Facility Type", validators=[DataRequired()])
    facility_address_1 = StringField(label="Address Line 1", validators=[DataRequired()])
    facility_address_2 = StringField(label="Address Line 2")
    facility_address_3 = StringField(label="Address Line 3")
    max_number_of_children = IntegerField(label="Max Number of Children")
    max_number_of_infants = IntegerField(label="Max Number of Infants")
    max_number_of_preschool_aged_children = IntegerField(label="Max Number of Preschool-Aged Children")
    max_number_of_school_age_children = IntegerField(label="Max Number of School-Aged Children")
    language_of_service = StringField(label="Language of Service", validators=[DataRequired()])
    operator_id = IntegerField(label="Operator ID", validators=[DataRequired()])
    designated_facility = BooleanField(label="Designated Facility")
    submit = SubmitField(label="Submit")
