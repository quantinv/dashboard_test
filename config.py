"""Configuration module for database and application settings."""
from typing import Dict, Any

# Database connection configuration (SQL Server)
DB_CONFIG: Dict[str, str] = {
    'SERVER': 'your-server-name',
    'DATABASE': 'your-database-name',
    'DRIVER': '{ODBC Driver 17 for SQL Server}',
}

# Application configuration
APP_CONFIG: Dict[str, Any] = {
    'PORT': 8051,
    'DEBUG': True,
    'THEME': 'CERULEAN',
}


def get_connection_string() -> str:
    """
    Returns SQL Server connection string.

    Returns:
        str: Connection string for pyodbc
    """
    return (
        f"DRIVER={DB_CONFIG['DRIVER']};"
        f"SERVER={DB_CONFIG['SERVER']};"
        f"DATABASE={DB_CONFIG['DATABASE']};"
        f"Trusted_Connection=yes;"
    )
