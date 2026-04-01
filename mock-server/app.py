from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

# Load customers from JSON file once at startup
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "customers.json")

with open(DATA_FILE, "r") as f:
    CUSTOMERS = json.load(f)


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/api/customers", methods=["GET"])
def get_customers():
    # Read pagination params from URL, e.g. ?page=1&limit=10
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    # Calculate which slice of the list to return
    start = (page - 1) * limit
    end = start + limit
    paginated = CUSTOMERS[start:end]

    return jsonify({
        "data": paginated,
        "total": len(CUSTOMERS),
        "page": page,
        "limit": limit
    })


@app.route("/api/customers/<customer_id>", methods=["GET"])
def get_customer(customer_id):
    # Search for customer by ID
    customer = next((c for c in CUSTOMERS if c["customer_id"] == customer_id), None)
    if customer is None:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify(customer)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
