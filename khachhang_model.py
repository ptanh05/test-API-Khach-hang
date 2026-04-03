from database import get_connection


class KhachHang:
    TABLE = "KhachHang"

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT MaKH, TenKH, DiaChi, SDT FROM KhachHang")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [{"MaKH": r.MaKH, "TenKH": r.TenKH, "DiaChi": r.DiaChi, "SDT": r.SDT} for r in rows]

    @staticmethod
    def get_by_id(ma_kh):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT MaKH, TenKH, DiaChi, SDT FROM KhachHang WHERE MaKH = ?", (ma_kh,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        if row:
            return {"MaKH": row.MaKH, "TenKH": row.TenKH, "DiaChi": row.DiaChi, "SDT": row.SDT}
        return None

    @staticmethod
    def create(data):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO KhachHang (MaKH, TenKH, DiaChi, SDT) VALUES (?, ?, ?, ?)",
            (data["MaKH"], data["TenKH"], data.get("DiaChi", ""), data.get("SDT", "")),
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update(ma_kh, data):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE KhachHang SET TenKH = ?, DiaChi = ?, SDT = ? WHERE MaKH = ?",
            (data["TenKH"], data.get("DiaChi", ""), data.get("SDT", ""), ma_kh),
        )
        conn.commit()
        rowcount = cursor.rowcount
        cursor.close()
        conn.close()
        return rowcount > 0

    @staticmethod
    def delete(ma_kh):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM KhachHang WHERE MaKH = ?", (ma_kh,))
        conn.commit()
        rowcount = cursor.rowcount
        cursor.close()
        conn.close()
        return rowcount > 0
