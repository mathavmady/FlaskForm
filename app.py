from flask import Flask,render_template,redirect,url_for,flash
from flask_migrate import Migrate
from extension import db
from dotenv import load_dotenv
from form import RegisterForm,Login
from model import Detail
import os
from flask_bcrypt import Bcrypt
from flask_login import LoginManager,login_user,login_required,logout_user
load_dotenv()


app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///FlaskForm.db'
app.config['SECRET_KEY']=os.getenv('SECRET_KEY')
db.init_app(app)
bcrypt=Bcrypt(app)
login_manager=LoginManager()
login_manager.init_app(app)
login_manager.login_view='login'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Detail, int(user_id))

migrate=Migrate(app,db)

@app.route('/',methods=["GET","POST"])
def home():
    form=RegisterForm()
    if form.validate_on_submit():
        password_hash=bcrypt.generate_password_hash(form.password.data).decode('utf-8')      
        data=Detail(
            name=form.name.data,
            email=form.email.data,
            department=form.department.data,
            gender=form.gender.data,
            password=password_hash
             )
        db.session.add(data)
        db.session.commit()
        flash("Submission Successful!","success")
        return redirect(url_for('home'))
    return render_template('home.html',form=form)

@app.route('/login',methods=["GET","POST"])
def login():
    form=Login()
    if form.validate_on_submit():
        user=db.session.execute(db.select(Detail).where(Detail.email==form.email.data)).scalar_one_or_none()
        if user and bcrypt.check_password_hash(user.password,form.password.data):
            login_user(user)
            flash("Login successful!","success")
            return redirect(url_for('home'))
        flash("Invalid email or password","danger")
    return render_template('login.html',form=form)

if __name__ == "__main__":
    app.run(debug=True)