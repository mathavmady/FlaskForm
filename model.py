from extension import db

class Detail(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100), nullable=True)
    email=db.Column(db.String(100),unique=True)
    department=db.Column(db.String(100))
    gender=db.Column(db.String(100))