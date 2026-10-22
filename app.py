from flask_sqlalchemy import SQLALchemy
from flask import render_template, Blueprint, url_for

app = Blueprint('app', __name__)

@app.route("/")
def home():
    return render_template("form.html")

@app.route("/submit", methods=['GET', 'POST'])
def submit():
    return render_template(url_for('app.home'))
