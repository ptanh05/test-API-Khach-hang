import pyodbc
from config import DB_CONFIG


def get_connection():
    if DB_CONFIG.get("trusted"):
        conn_str = (
            f"DRIVER={{{DB_CONFIG['driver']}}};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
            f"Trusted_Connection=yes;"
            f"TrustServerCertificate=yes;"
        )
    else:
        conn_str = (
            f"DRIVER={{{DB_CONFIG['driver']}}};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
            f"UID={DB_CONFIG['username']};"
            f"PWD={DB_CONFIG['password']};"
            f"TrustServerCertificate=yes;"
        )
    return pyodbc.connect(conn_str)


def init_database():
    """Tao bang KhachHang neu chua ton tai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        IF NOT EXISTS (
            SELECT * FROM sysobjects WHERE name = 'KhachHang' AND xtype = 'U'
        )
        BEGIN
            CREATE TABLE KhachHang (
                MaKH NVARCHAR(50) PRIMARY KEY,
                TenKH NVARCHAR(100) NOT NULL,
                DiaChi NVARCHAR(255),
                SDT NVARCHAR(20)
            )
        END
    """)
    conn.commit()
    cursor.close()
    conn.close()
