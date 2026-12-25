import sqlite3

import requests
from flask import Flask, jsonify, render_template

import database

API_URL = "https://dummyjson.com/quotes/random"

app = Flask(__name__)
database.init_db()


def fetch_quote():
    """Get one quote from the API. Raises an error if anything is wrong."""
    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("Unexpected response")
    quote, author = data.get("quote"), data.get("author")
    if not all(isinstance(v, str) and v.strip() for v in (quote, author)):
        raise ValueError("Missing quote or author")
    return {"quote": quote.strip(), "author": author.strip()}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/quote")
def new_quote():
    try:
        result = fetch_quote()
    except (requests.RequestException, ValueError):
        # API is down: show a saved quote instead, if we have one
        try:
            saved = database.get_saved_quote()
        except sqlite3.Error:
            saved = None
        message = "The quote service is unavailable."
        message += " Here is one from your history." if saved else " Please try again soon."
        return jsonify({**(saved or {}), "message": message}), 200 if saved else 503
    try:
        database.save_quote(result["quote"], result["author"])
    except sqlite3.Error:
        result["message"] = "This quote could not be saved to history."
    return jsonify(result)


@app.route("/api/history")
def history():
    try:
        return jsonify(database.get_history())
    except sqlite3.Error:
        return jsonify({"message": "History could not be loaded."}), 500


if __name__ == "__main__":
    app.run()
