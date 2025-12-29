from flask import Flask, request, render_template, jsonify
from openpyxl import load_workbook
from datetime import datetime

app = Flask(__name__)

FILE = "attendance.xlsx"

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/attendance", methods=["POST"])
def attendance():
    data = request.json

    # Final authority numeric validation
    if not str(data.get("empId", "")).isdigit() or not str(data.get("vendorCode", "")).isdigit():
        return jsonify({"error": "Employee ID and Vendor Code must be numeric"}), 400

    wb = load_workbook(FILE)
    ws = wb.active

    ws.append([
        datetime.now(),
        int(data["empId"]),
        data["empName"],
        int(data["vendorCode"]),
        data["vendorName"],
        data["punchType"],
        data["latitude"],
        data["longitude"],
        data["accuracy"]
    ])

    wb.save(FILE)

    return jsonify({"message": "Attendance recorded successfully"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
