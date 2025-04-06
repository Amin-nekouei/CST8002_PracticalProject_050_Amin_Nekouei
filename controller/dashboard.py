# controller/dashboard.py

"""
File name: [dashboard.py]
@ author Amin Nekouei - 041139675
Course: CST8002_050
Assignment: Practical Project 1
Date: 26 - 1 - 2025
Professor: Todd Keuleman
Dashboard Module
Provides a Dash-based data visualization dashboard integrated into a Flask app.
Generates 4 different charts based on licensed childcare facility data:
- Vertical bar chart of facility count by region
- Horizontal bar chart of facility count by district
- Pie chart of facility distribution by type
- Scatter plot of max children vs. max infants capacity
"""

from dash import Dash, dcc, html
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd
from collections import Counter


class Dashboard:
    """
    Dashboard class that embeds a Dash app within a Flask application.

    Attributes:
        records (List[dto.DTO]): List of facility DTO records loaded from CSV/database.
        dash_app (Dash): The Dash application instance mounted on the Flask server.
    """

    def __init__(self, flask_app, records):
        """
        Initializes the dashboard and mounts it under `/dashboard/`.

        Args:
            flask_app (Flask): The main Flask app to attach Dash to.
            records (List[dto.DTO]): List of data transfer objects (DTOs) containing facility data.
        """
        self.records = records
        self.dash_app = Dash(
            __name__,
            server=flask_app,
            url_base_pathname='/dashboard/',
            external_stylesheets=[dbc.themes.BOOTSTRAP]
        )
        self._init_layout()

    def create_dataframe(self):
        """
        Converts the DTO records into a Pandas DataFrame with relevant fields.

        Returns:
            pd.DataFrame: DataFrame containing region, district, type, children, and infant capacity.
        """
        return pd.DataFrame([{
            'Region': rec._region,
            'District': rec._district,
            'Facility Type': rec._facility_type,
            'Children': rec._max_number_of_children,
            'Infants': rec._max_number_of_infants
        } for rec in self.records])

    def _init_layout(self):
        """
        Prepares and defines the layout of the Dash dashboard with 4 visualizations in a 2x2 grid.
        """
        df = self.create_dataframe()

        # Vertical Bar Chart: Facilities by Region
        region_counts = df['Region'].value_counts().reset_index()
        region_counts.columns = ['Region', 'Facility Count']
        bar_fig = px.bar(region_counts, x='Region', y='Facility Count',
                         title='Facilities by Region',
                         labels={'Region': 'Region', 'Facility Count': 'Facility Count'})

        # Horizontal Bar Chart: Facilities by District
        district_counts = df['District'].value_counts().reset_index()
        district_counts.columns = ['District', 'Facility Count']
        hbar_fig = px.bar(district_counts, x='Facility Count', y='District', orientation='h',
                          title='Facilities by District',
                          labels={'District': 'District', 'Facility Count': 'Facility Count'})

        # Pie Chart: Facilities by Type
        type_counts = df['Facility Type'].value_counts().reset_index()
        type_counts.columns = ['Facility Type', 'Count']
        pie_fig = px.pie(type_counts, values='Count', names='Facility Type',
                         title='Facility Distribution by Type')

        # Scatter Plot: Max Children vs Max Infants
        scatter_fig = px.scatter(df, x='Infants', y='Children',
                                 title='Max Children vs Max Infants Capacity',
                                 labels={'Infants': 'Max Infants', 'Children': 'Max Children'})

        # Define layout: 2x2 grid of charts with a back button
        self.dash_app.layout = dbc.Container([
            html.H2("Childcare Facility DashBoard", className="text-center my-4"),

            dbc.Row([
                dbc.Col(dcc.Graph(figure=bar_fig), md=6),
                dbc.Col(dcc.Graph(figure=hbar_fig), md=6),
            ], className="mb-4"),

            dbc.Row([
                dbc.Col(dcc.Graph(figure=pie_fig), md=6),
                dbc.Col(dcc.Graph(figure=scatter_fig), md=6),
            ]),

            html.Div(className="text-center mt-4 mb-5", children=[
                html.A("← Back to Home", href="/", className="btn btn-success btn-lg")
            ])
        ])
