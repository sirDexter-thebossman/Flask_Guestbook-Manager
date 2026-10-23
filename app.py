from flask import Flask, render_template, Blueprint, url_for, request, redirect, flash 
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"
app.config["SECRET_KEY"] = "change-this-later"   # needed for flash()
db = SQLAlchemy(app)
contacts = Blueprint('contacts', __name__)
app.register_blueprint(contacts)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(30))
    tags = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
# creates contacts.db on first run
with app.app_context():
    db.create_all()

@contacts.route("/")
def home():
    return render_template("form.html")

@contacts.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"].strip()
        if not name:
            flash("Name is required.")
            return render_template("form.html", contact=None)
        contact = Contact()
        db.session.add(contact)
        db.session.commit()
        flash("Contact added.")
        return redirect(url_for("index"))
    return render_template("form.html", contact=None)

@contacts.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    contact = Contact.query.get_or_404(id)
    if request.method == "POST":
        contact.name = request.form["name"].strip()
        contact.email = request.form["email"].strip()
        contact.phone = request.form["phone"].strip()
        contact.message = request.form["message"].strip()
        db.session.commit()
        flash("Contact updated.")
        return redirect(url_for("index"))
    return render_template("form.html", contact=contact)

@contacts.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    contact = Contact.query.get_or_404(id)
    db.session.delete(contact)
    db.session.commit()
    flash("Contact deleted.")
    return redirect(url_for("index"))

@contacts.route("/submit", methods=['GET', 'POST'])
def submit():
    return render_template(url_for('app.home'))
