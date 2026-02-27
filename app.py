import datetime
import os
from flask import Flask, render_template, request
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)

    client = MongoClient(os.getenv("MONGODB_URI"))
    app.db = client.library


    @app.route("/", methods=["GET", "POST"])
    def home():
        # Inserts a document
        if request.method == "POST":
            title = request.form.get("title")
            app.db.books.insert_one({"title": title})

        # Retrieves all documents in the collection
        collection = app.db.books.find()

        return render_template("home.html", collection=collection)
    
    return app