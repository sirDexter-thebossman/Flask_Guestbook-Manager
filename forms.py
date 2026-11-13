from flask_wtf import FlaskForm
from wtforms import (PasswordField, StringField, SubmitField, BooleanField, TextAreaField)
from wtforms.validators import (DataRequired, Email, EqualTo, Length, ValidationError, Optional)
from models import User

def normalize_email(value):
    return value.strip().lower() if value else value

class SignUpForm(FlaskForm):
    name =  StringField("Full name", validators=[DataRequired(),
                                                Length(max=80)])
    email = StringField("Email", validators=[DataRequired(), Email(), 
            Length(max=120)], filters=[normalize_email])
    password = PasswordField("Password", validators=[DataRequired(),
            Length(min=8, message="Create your password with at least 8 characters")])
    confirm_password = PasswordField("Confirm password", validators=[DataRequired(), EqualTo("password",
message="Passwords must match.")])
    submit = SubmitField("Create account")

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError("That email is already registered. Try logging in.")

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()], filters=[normalize_email])
    password = PasswordField("Password", validators=[DataRequired()])
    remember = BooleanField("Keep me logged in")
    submit = SubmitField("Log in")

class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=100)])
    email = StringField("Email", validators=[Optional(), Email(), Length(max=120)])
    phone = StringField("Phone", validators=[Optional(), Length(max=15)])
    tags = TextAreaField("Tags", validators=[Optional(), Length(max=500)])
    submit = SubmitField("Add contact")