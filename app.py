from flask import Flask, render_template, Blueprint, url_for, request, redirect, flash, abort
from flask_sqlalchemy import SQLAlchemy
from flask_login import ( LoginManager, current_user, login_user, login_required, logout_user )
from flask_wtf.csrf import CSRFProtect
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from forms import ContactForm, SignUpForm, LoginForm
from models import db, User, Contact 
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///contacts.db"
app.config["SECRET_KEY"] = "change-this-later"   # needed for flash()
db.init_app(app)
csrf = CSRFProtect(app)
login_manager = LoginManager(app)
login_manager.login_view = "page.login" # type: ignore
login_manager.login_message_category = "info"
page = Blueprint('page', __name__)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# creates contacts.db on first run
with app.app_context():
    db.create_all()

@page.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("page.contacts"))
    return redirect(url_for("page.signup"))

@page.route("/signup", methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for("page.contacts"))
    form = SignUpForm()
    if form.validate_on_submit():
        user = User(name=(form.name.data or "").strip(), email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash("That email is already registered.", "danger")
            return render_template("form.html", form=form)
        login_user(user)
        flash(f"Welcome, {user.name}! Your account has been created.", "success")
        return redirect(url_for("page.contacts"))
    return render_template("form.html", form=form)

def is_safe_redirect(target):
    return (
        bool(target)
        and target.startswith("/")
        and not target.startswith("//")
        and "\\" not in target
    )

def get_owned_contact(contact_id):
    contact = db.get_or_404(Contact, contact_id)
    if contact.user_id != current_user.id:
        abort(404)
    return contact

@page.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("page.contacts"))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get("next")
            if is_safe_redirect(next_page):
                return redirect(next_page or url_for("page.contacts"))
            return redirect(url_for("page.contacts"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html", form=form)

@page.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("page.login"))

@page.route("/contacts")
@login_required
def contacts():
    search = request.args.get("q", "").strip()
    query = Contact.query.filter_by(user_id=current_user.id)
    if search:
        pattern = f"%{search}%"
        query = query.filter(
            or_(Contact.name.ilike(pattern), Contact.email.ilike(pattern))
        )
    all_contacts = query.order_by(Contact.name).all()
    return render_template("contacts.html", contacts=all_contacts, search=search)

@page.route("/contacts/new", methods=["GET", "POST"])
@login_required
def add():
    form = ContactForm()
    if form.validate_on_submit():
        contact = Contact(
            user_id=current_user.id, # type: ignore
            name=form.name.data.strip(), # type: ignore
            email=form.email.data.strip() or None, # type: ignore
            phone=form.phone.data.strip() or None, # type: ignore
            tags=form.tags.data.strip() or None, # type: ignore
        )
        db.session.add(contact)
        db.session.commit()
        flash(f"{contact.name} was added.", "success")
        return redirect(url_for("page.contacts"))
    return render_template("contact_form.html", form=form, heading="Add a contact")

@page.route("/contacts/<int:contact_id>/edit", methods=["GET", "POST"])
@login_required
def edit(contact_id):
    contact = get_owned_contact(contact_id)
    form = ContactForm(obj=contact)
    if form.validate_on_submit():
        contact.name = form.name.data.strip() # type: ignore
        contact.email = form.email.data.strip() or None # type: ignore
        contact.phone = form.phone.data.strip() or None # type: ignore
        contact.tags = form.tags.data.strip() or None # type: ignore
        db.session.commit()
        flash(f"Contact successfully updated to {contact.name}.")
        return redirect(url_for("page.contacts"))
    return render_template("contact_form.html", form=form, heading="Edit contact")

@page.route("/contacts/<int:contact_id>/delete", methods=["POST"])
@login_required
def delete(contact_id):
    contact = get_owned_contact(contact_id)
    db.session.delete(contact)
    db.session.commit()
    flash("Contact deleted.")
    return redirect(url_for("page.contacts"))

app.register_blueprint(page) #Import after db and login_manager