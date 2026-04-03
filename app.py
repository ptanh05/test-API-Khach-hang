from flask import Flask, jsonify, request
from database import init_database
from khachhang_model import KhachHang

app = Flask(__name__)

with app.app_context():
    init_database()


@app.route("/api/khachhang", methods=["GET"])
def get_all_khachhang():
    kh_list = KhachHang.get_all()
    return jsonify(kh_list)


@app.route("/api/khachhang/<ma_kh>", methods=["GET"])
def get_khachhang(ma_kh):
    kh = KhachHang.get_by_id(ma_kh)
    if kh is None:
        return jsonify({"error": "Khong tim thay khach hang"}), 404
    return jsonify(kh)


@app.route("/api/khachhang", methods=["POST"])
def create_khachhang():
    data = request.get_json()
    if not data or "MaKH" not in data or "TenKH" not in data:
        return jsonify({"error": "Thieu MaKH hoac TenKH"}), 400
    try:
        KhachHang.create(data)
        return jsonify({"message": "Them khach hang thanh cong"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/khachhang/<ma_kh>", methods=["PUT"])
def update_khachhang(ma_kh):
    data = request.get_json()
    if not data or "TenKH" not in data:
        return jsonify({"error": "Thieu TenKH"}), 400
    success = KhachHang.update(ma_kh, data)
    if not success:
        return jsonify({"error": "Khong tim thay khach hang"}), 404
    return jsonify({"message": "Cap nhat thanh cong"})


@app.route("/api/khachhang/<ma_kh>", methods=["DELETE"])
def delete_khachhang(ma_kh):
    success = KhachHang.delete(ma_kh)
    if not success:
        return jsonify({"error": "Khong tim thay khach hang"}), 404
    return jsonify({"message": "Xoa khach hang thanh cong"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
