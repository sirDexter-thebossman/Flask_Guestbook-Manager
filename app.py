from flask import Flask, render_template, Blueprint, url_for, request, redirect, flash 
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"
app.config["SECRET_KEY"] = "change-this-later"   # needed for flash()
db = SQLAlchemy(app)
app = Blueprint('app', __name__)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(30))
    message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
# creates contacts.db on first run

@app.route("/")
def home():
    return render_template("form.html")

@app.route("/submit", methods=['GET', 'POST'])
def submit():
    return render_template(url_for('app.home'))
