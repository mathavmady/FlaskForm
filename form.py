from flask_wtf import FlaskForm
from model import Detail
from extension import db
from wtforms import StringField,SelectField,RadioField,EmailField,SubmitField,PasswordField
from wtforms.validators import Length,DataRequired,Email,ValidationError,EqualTo
class RegisterForm(FlaskForm):
    name=StringField("User Name",
                     validators=[DataRequired(),Length(3,30)],
                     render_kw={"class":"form-control","placeholder":"Enter your name"})
    email=EmailField("Email",validators=[DataRequired(), Email()] , render_kw={"class":"form-control","placeholder":"Enter your email id"})
    department=SelectField("Department", render_kw={"class": "form-select"},choices=[("ai","AI & DS"),("cse","COMPUTER SCIENCE"),("it","INFORMATION TECHNOLOGY")])
    gender=RadioField("Gender",choices=[('male','Male'),('female','Female')])
    submit = SubmitField("Submit",render_kw={"class": "btn btn-primary"})
    password=PasswordField("password",
                           render_kw={"class":"form-control","placeholder":"Enter a password"},
                           validators=[DataRequired(),Length(max=6)]
                           )
    confirm_password=PasswordField("password",
                               render_kw={"class":"form-control","placeholder":"Enter a password"},
                               validators=[DataRequired(),EqualTo("password")]
                               )
    def validate_email(self,email):
        emaildb=db.session.execute(
            db.select(Detail).filter_by(email=email.data)
        ).scalar_one_or_none()
        if emaildb:
            raise ValidationError("Email Already Exists!")


class Login(FlaskForm):
   email=EmailField("Email",validators=[DataRequired(), Email()] , render_kw={"class":"form-control","placeholder":"Enter your email id"})
   password=PasswordField("password",
                                  render_kw={"class":"form-control","placeholder":"Enter a password"},
                                  validators=[DataRequired(),Length(max=6)])
   submit=SubmitField("Submit",render_kw={"class": "btn btn-primary"})