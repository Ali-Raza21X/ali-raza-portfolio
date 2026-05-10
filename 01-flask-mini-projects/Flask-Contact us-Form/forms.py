from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,EmailField
from wtforms.validators import DataRequired

class contactForm(FlaskForm):
    name=StringField(label="UserName:",validators=[DataRequired()])
    email=EmailField(label="Email:",validators=[DataRequired()])
    message=StringField(label="Enter Message:")
    submit=SubmitField(label='Submit')