"""Global data loader - loads shared data at application startup."""
from typing import Dict, Any


def load_global_data() -> Dict[str, Any]:
    """
    Load global data at application startup.

    Framework placeholder for SQL Server connections and shared datasets.
    Data is loaded once and stored in-memory, accessible by all dashboards.

    Returns:
        Dict[str, Any]: Dictionary of global datasets

    Example implementation:
        import pyodbc
        import pandas as pd
        from config import get_connection_string

        conn = pyodbc.connect(get_connection_string())

        # Load stock returns data
        stock_returns = pd.read_sql(
            'SELECT * FROM stock_returns', conn
        )

        # Load portfolio metadata
        portfolios = pd.read_sql(
            'SELECT * FROM portfolios', conn
        )

        conn.close()

        return {
            'stock_returns': stock_returns,
            'portfolios': portfolios,
        }
    """
    # Placeholder - no actual implementation yet
    return {
        # 'stock_returns': None,
        # 'portfolios': None,
    }
