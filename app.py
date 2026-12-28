from flask import Flask,flash, redirect,url_for,render_template, session
from flask_sqlalchemy import SQLAlchemy
import os
from wtforms import StringField, PasswordField,SubmitField
from flask_wtf import FlaskForm
from wtforms.validators import Email ,DataRequired, Length, EqualTo
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import  current_user,login_required,LoginManager,UserMixin,login_user,logout_user

app=Flask(__name__)
login_manager=LoginManager(app)
login_manager.login_view='login'


basedir= os.path.abspath(os.path.dirname(__file__))
app.config['SECRET_KEY']='mykey'
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///'+os.path.join(basedir, 'user.db')
app.config['SQLALCHEMY_TRACK_MODIFICATION']= False

db = SQLAlchemy(app) 

class User(db.Model, UserMixin ):
    __tablename__= "users"
    
    id=db.Column(db.Integer , primary_key=True)
    first_name=db.Column(db.Text, nullable=False)
    last_name=db.Column(db.Text, nullable=False)
    mobile=db.Column(db.String, nullable=False)
    email=db.Column(db.Text, unique=True, nullable=False)
    password=db.Column(db.Text, nullable=False)
    
    def __init__(self, first_name, last_name, mobile, email , password):
        self.first_name=first_name
        self.last_name=last_name
        self.mobile=mobile
        self.email=email
        self.password=password
        
        
    def __repr__(self):
        return f'{self.id}- {self.first_name} {self.last_name}'
    
    
    
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
   


class RegisterForm(FlaskForm):
    first_name=StringField('First Name', validators=[DataRequired()])
    last_name=StringField('Last Name', validators=[DataRequired()])
    mobile=StringField('Mobile No.', validators=[DataRequired(), Length(min=10, max=10)])
    email=StringField('Email', validators=[DataRequired(), Email()])
    password=PasswordField('Password', validators=[DataRequired(), Length(min=4)])
    confirm_password=PasswordField('Confirm password', validators=[DataRequired(), EqualTo('password', message='Password must match')])
    submit=SubmitField('Register')



class LoginForm(FlaskForm):
    email=StringField('Email', validators=[DataRequired(), Email()])
    password=PasswordField('Password', validators=[DataRequired(), Length(min=4)])
    submit=SubmitField('Login')
    
@app.route('/', methods=['GET', 'POST'])
def register():
    form=RegisterForm()
    
    if form.validate_on_submit():
        user= User.query.filter_by(email=form.email.data).first()
        
        if user:
            flash('email already exists! Please login.','danger')
            return redirect(url_for('login'))
        
        hashed_password=generate_password_hash(form.password.data)
        
        new_user=User(
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            mobile=form.mobile.data,
            email=form.email.data,
            password=hashed_password
        )
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration done! Please log in ', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form=LoginForm()
    
    if form.validate_on_submit():
        user=User.query.filter_by(email=form.email.data).first()
        
        if not user:
            flash('Email not found! Register First', 'danger')
            return redirect(url_for('register'))
        
        if not check_password_hash(user.password, form.password.data):
            flash('wrong password!', 'danger')
            return redirect(url_for('login'))
        
        login_user(user)
        
        flash('login successfully', 'success')
        return redirect(url_for('dashboard'))
    return render_template('login.html', form=form)

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    
    flash('logout successfully', 'success')
    return redirect(url_for('register'))
        
if __name__=='__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
        
        
        
        
    
        
        
    
   
        
        
    
    

