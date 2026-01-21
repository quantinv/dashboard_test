"""Example dashboard - template showing modular dashboard patterns."""
import dash
from dash import html, dcc, callback, Output, Input
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
import pandas as pd
import plotly.express as px
from data.loaders.example_loader import load_example_data

# Register this page with the Pages plugin
dash.register_page(
    __name__,
    path='/example',
    name='Example Dashboard',
    order=1
)

# Load initial data
df = load_example_data()

# Static layout (on-demand refresh via button)
layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H2(
                'Example Dashboard',
                className="text-primary text-center mb-3"
            ),
            html.P(
                "Template dashboard showing component patterns and data loading.",
                className="text-center text-muted mb-4"
            )
        ])
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Button(
                "Refresh Data",
                id='example-refresh-button',
                color="primary",
                className="mb-3"
            )
        ])
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Label("Select Metric:"),
            dbc.RadioItems(
                options=[
                    {"label": "Population", "value": "pop"},
                    {"label": "Life Expectancy", "value": "lifeExp"},
                    {"label": "GDP per Capita", "value": "gdpPercap"}
                ],
                value='lifeExp',
                inline=True,
                id='example-radio-buttons'
            )
        ])
    ], className="mb-3"),

    dbc.Row([
        dbc.Col([
            html.H5("Data Grid"),
            dag.AgGrid(
                id='example-grid',
                rowData=df.to_dict('records'),
                columnDefs=[{"field": i} for i in df.columns],
                defaultColDef={"sortable": True, "filter": True},
                dashGridOptions={"pagination": True, "paginationPageSize": 10}
            )
        ], width=6),

        dbc.Col([
            html.H5("Histogram"),
            dcc.Graph(figure={}, id='example-graph')
        ], width=6),
    ]),

], fluid=True)


# Callback to update graph based on radio selection
@callback(
    Output('example-graph', 'figure'),
    Input('example-radio-buttons', 'value')
)
def update_graph(col_chosen: str) -> px.histogram:
    """
    Update histogram based on selected metric.

    Args:
        col_chosen: Column name to display

    Returns:
        px.histogram: Updated histogram figure
    """
    df = load_example_data()
    fig = px.histogram(
        df,
        x='continent',
        y=col_chosen,
        histfunc='avg',
        title=f'Average {col_chosen} by Continent'
    )
    return fig


# Callback to refresh data grid
@callback(
    Output('example-grid', 'rowData'),
    Input('example-refresh-button', 'n_clicks'),
    prevent_initial_call=True
)
def refresh_data(n_clicks: int) -> list:
    """
    Refresh data grid when button is clicked.

    Args:
        n_clicks: Number of button clicks

    Returns:
        list: Updated row data for grid
    """
    df_refreshed = load_example_data()
    return df_refreshed.to_dict('records')
