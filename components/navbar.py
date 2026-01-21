"""Navigation bar component - auto-generates links from page registry."""
import dash_bootstrap_components as dbc
from dash import page_registry


def create_navbar() -> dbc.NavbarSimple:
    """
    Creates top navigation bar with links to all registered pages.

    Auto-generates nav items from dash.page_registry. As new pages are added
    to the pages/ directory and registered, they automatically appear here.

    Returns:
        dbc.NavbarSimple: Bootstrap navbar component
    """
    nav_items = [
        dbc.NavItem(dbc.NavLink(page['name'], href=page['path']))
        for page in page_registry.values()
    ]

    return dbc.NavbarSimple(
        children=nav_items,
        brand="Quantitative Equity Dashboard",
        brand_href="/",
        color="primary",
        dark=True,
        className="mb-4"
    )
