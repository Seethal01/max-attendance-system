from flask import Flask, request, render_template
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

    wb = load_workbook(FILE)
    ws = wb.active

    ws.append([
        datetime.now(),
        data["empId"],
        data["empName"],
        data["vendorCode"],
        data["vendorName"],
        data["punchType"],
        data["latitude"],
        data["longitude"],
        data["accuracy"]
    ])

    wb.save(FILE)
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
