from flask import render_template, Blueprint, url_for, Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"
app.config["SECRET_KEY"] = "change-this-later"   # needed for flash()
db = SQLAlchemy(app)
app = Blueprint('app', __name__)

@app.route("/")
def home():
    return render_template("form.html")

@app.route("/submit", methods=['GET', 'POST'])
def submit():
    return render_template(url_for('app.home'))
