from flask_wtf import FlaskForm
from model import Detail
from extension import db
from wtforms import StringField,SelectField,RadioField,EmailField,SubmitField
from wtforms.validators import Length,DataRequired,Email,ValidationError
class RegisterForm(FlaskForm):
    name=StringField("User Name",
                     validators=[DataRequired(),Length(3,30)],
                     render_kw={"class":"form-control","placeholder":"Enter your name"})
    email=EmailField("Email",validators=[DataRequired(), Email()] , render_kw={"class":"form-control","placeholder":"Enter your email id"})
    department=SelectField("Department", render_kw={"class": "form-select"},choices=[("ai","AI & DS"),("cse","COMPUTER SCIENCE"),("it","INFORMATION TECHNOLOGY")])
    gender=RadioField("Gender",choices=[('male','Male'),('female','Female')])
    submit = SubmitField("Submit",render_kw={"class": "btn btn-primary"})

    def validate_email(self,email):
        emaildb=db.session.execute(
            db.select(Detail).filter_by(email=email.data)
        ).scalar_one_or_none()
        if emaildb:
            raise ValidationError("Email Already Exists!")