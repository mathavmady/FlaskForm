from extension import db
from flask_login import UserMixin
class Detail(db.Model,UserMixin):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100), nullable=True)
    email=db.Column(db.String(100),unique=True)
    department=db.Column(db.String(100))
    gender=db.Column(db.String(100))
    password=db.Column(db.String(100), nullable=True)
    confirm_pass=db.Column(db.String(100),nullable=True)
