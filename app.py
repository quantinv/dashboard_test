"""Main application file - orchestrates the modular dashboard framework."""
from dash import Dash, page_container
import dash_bootstrap_components as dbc
from components.navbar import create_navbar
from data.global_loader import load_global_data
from config import APP_CONFIG

# Initialize app with Pages plugin enabled
app = Dash(
    __name__,
    use_pages=True,  # Enable Pages plugin for auto-discovery
    external_stylesheets=[dbc.themes.CERULEAN],
    suppress_callback_exceptions=True
)

# Load global data at startup (in-memory storage)
global_data = load_global_data()

# Main layout: navbar + page container
app.layout = dbc.Container([
    create_navbar(),
    page_container  # Auto-renders current page based on URL
], fluid=True)

if __name__ == '__main__':
    app.run(
        debug=APP_CONFIG['DEBUG'],
        port=APP_CONFIG['PORT']
    )
