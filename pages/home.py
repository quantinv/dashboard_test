"""Home page - landing page for the dashboard application."""
import dash
from dash import html
import dash_bootstrap_components as dbc

# Register this page with the Pages plugin
dash.register_page(
    __name__,
    path='/',
    name='Home',
    order=0
)

# Static layout
layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1(
                "Quantitative Equity Dashboard",
                className="text-center text-primary mb-4"
            )
        ])
    ]),
    dbc.Row([
        dbc.Col([
            html.H3("Welcome", className="mb-3"),
            html.P(
                "Select a dashboard from the navigation bar above to view analytics.",
                className="lead"
            ),
            html.Hr(),
            html.H4("Framework Features:", className="mt-4 mb-3"),
            html.Ul([
                html.Li("Modular architecture - one .py file per dashboard"),
                html.Li("Auto-discovery of new dashboards in pages/ directory"),
                html.Li("Auto-generated navigation bar"),
                html.Li("Support for global data loading at startup"),
                html.Li("Support for dashboard-specific data loading"),
                html.Li("SQL Server integration placeholders"),
            ]),
            html.Hr(),
            html.H4("Adding a New Dashboard:", className="mt-4 mb-3"),
            html.Ol([
                html.Li("Create new file in pages/ directory (e.g., pages/my_dashboard.py)"),
                html.Li("Register page: dash.register_page(__name__, path='/my-path', name='My Dashboard')"),
                html.Li("Define layout variable with your dashboard content"),
                html.Li("Navigation bar automatically updates"),
            ]),
        ], width={"size": 10, "offset": 1})
    ])
], fluid=True)
