from flask import Flask, render_template, request, redirect, url_for
import json
import os
import uuid

app = Flask(__name__)

DATA_FILE = "data/transactions.json"

@app.route("/")
def home():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            transactions = json.load(f)
    else:
        transactions = []


    balance = 0
    for t in transactions:
        if t["type"] == "income":
            balance += t["amount"]
        else:
            balance -= t["amount"]

    return render_template("index.html", transactions=transactions,balance=balance)

@app.route("/add", methods=["POST"])
def add_transaction():
    t_type = request.form.get("type")
    amount = int(request.form.get("amount"))
    note = request.form.get("note")

    with open(DATA_FILE, "r") as f:
        transactions = json.load(f)

    transactions.append({
        "id": str(uuid.uuid4()),
        "type": t_type,
        "amount": amount,
        "note": note
    })

    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=4)

    return redirect(url_for("home"))


@app.route("/delete/<id>")
def delete_transaction(id):
    with open(DATA_FILE, "r") as f:
        transactions = json.load(f)

    transactions = [t for t in transactions if t["id"] != id]

    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=4)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)