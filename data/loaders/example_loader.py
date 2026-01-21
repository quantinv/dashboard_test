"""Example dashboard data loader - loads dashboard-specific data."""
import pandas as pd


def load_example_data() -> pd.DataFrame:
    """
    Load data specific to example dashboard.

    Framework placeholder for dashboard-specific data loading.
    Called when dashboard needs to refresh data.

    Returns:
        pd.DataFrame: Dashboard data

    Example implementation:
        import pyodbc
        from config import get_connection_string

        conn = pyodbc.connect(get_connection_string())

        df = pd.read_sql('''
            SELECT *
            FROM dashboard_specific_table
            WHERE date >= DATEADD(month, -12, GETDATE())
        ''', conn)

        conn.close()
        return df
    """
    # Placeholder - using sample data from plotly for demonstration
    df = pd.read_csv(
        'https://raw.githubusercontent.com/plotly/datasets/master/gapminder2007.csv'
    )
    return df
