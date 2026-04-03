import os

# SQL Server connection config
DB_CONFIG = {
    "server": os.getenv("DB_SERVER", "THEANH"),
    "database": os.getenv("DB_NAME", "KhachHangDB"),
    "username": os.getenv("DB_USER", ""),
    "password": os.getenv("DB_PASS", ""),
    "driver": "ODBC Driver 17 for SQL Server",
    "trusted": True,  # Windows Authentication
}
