from flask import Flask,render_template,redirect,url_for,flash
from flask_migrate import Migrate
from extension import db
from dotenv import load_dotenv
from form import RegisterForm
from model import Detail
import os

load_dotenv()
app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///FlaskForm.db'
app.config['SECRET_KEY']=os.getenv('SECRET_KEY')
db.init_app(app)
migrate=Migrate(app,db)



@app.route('/',methods=["GET","POST"])
def home():
    form=RegisterForm()
    if form.validate_on_submit():
        data=Detail(
            name=form.name.data,
            email=form.email.data,
            department=form.department.data,
            gender=form.gender.data
        )
        db.session.add(data)
        db.session.commit()
        flash("Submission Successful!","success")
        return redirect(url_for('home'))
    return render_template('home.html',form=form)

if __name__ == "__main__":
    app.run(debug=True)