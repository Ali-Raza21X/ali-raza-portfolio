from flask_wtf import FlaskForm
from wtforms import SubmitField,StringField,PasswordField,IntegerField,EmailField
from wtforms.validators import DataRequired,Length   


class AddForm(FlaskForm):
    book_name=StringField(
        'Book_Name',
        validators=[DataRequired(),
        Length(min=3,max=100)])
    
    book_writer=StringField('Book_Writer',
    validators=[DataRequired()])
    
    published_year=IntegerField('Year',
    validators=[DataRequired()])
    
    submit=SubmitField('Add Book')

class RegisterForm(FlaskForm):
    name=StringField('UserName',validators=[DataRequired()])
    email=EmailField('Email',validators=[DataRequired()])
    password=PasswordField('Password',validators=[DataRequired(),Length(min=3,max=20)])
    confirm_password=PasswordField('Confirm_Password',validators=[DataRequired(),Length(min=3,max=20)])
    submit=SubmitField('Register')

class LoginForm(FlaskForm):
    email=EmailField('Email',validators=[DataRequired()])
    password=PasswordField('Password',validators=[DataRequired()])
    submit=SubmitField('Login')

