from flask import Flask, render_template, abort, jsonify
import json
from pathlib import Path

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent
with open(ROOT / "products.json", encoding="utf-8") as file:
    PRODUCTS = json.load(file)

@app.route("/")
def catalog():
    return render_template("catalog.html", products=PRODUCTS)

@app.route("/perfume/<slug>")
def perfume_detail(slug):
    product = next((p for p in PRODUCTS if p["slug"] == slug), None)
    if product is None:
        abort(404)
    return render_template("detail.html", product=product)

@app.route("/api/products")
def api_products():
    return jsonify(PRODUCTS)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
