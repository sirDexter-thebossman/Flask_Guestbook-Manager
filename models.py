from flask_login import UserMixin
from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

db = SQLAlchemy()

def utcnow():
    return datetime.now(timezone.utc)

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), nullable= False)
    email = db.Column(db.String(120), nullable= False, unique= True, index= True)
    password_hash = db.Column(db.String(256), nullable = False)
    created_at = db.Column(db.DateTime, default = utcnow)
    contacts =  db.relationship(
        "Contact", backref="owner", lazy=True, cascade="all, delete-orphan"
    )

    def __init__(self, name, email):
        self.name = name
        self.email = email
        
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(30))
    tags = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable= False)