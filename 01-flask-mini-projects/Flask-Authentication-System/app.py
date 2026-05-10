from flask import Flask, render_template, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from forms import RegisterForm, LoginForm
import bcrypt


app=Flask(__name__)
app.config['SECRET_KEY'] = '1234'


app = Flask(__name__)
app.config['SECRET_KEY'] = '1234'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(60),nullable=False)


@app.route('/')
def home():
    if 'email' in session:
        return render_template('index.html')
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():

        existing_user = User.query.filter_by(username=form.username.data).first()
        if existing_user:
            flash("Username already exists")
            return redirect(url_for('register'))

        hashed_pw = bcrypt.hashpw(
            form.password.data.encode('utf-8'),
            bcrypt.gensalt()
        )

        new_user = User(
            username=form.username.data,
            email=form.email.data,
            password=hashed_pw
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please login.")
        return redirect(url_for('login'))

    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(email=form.email.data).first()

        if user and bcrypt.checkpw(
            form.password.data.encode('utf-8'),
            user.password
        ):
            session['email'] = user.email
            return redirect(url_for('home'))
        else:
            flash("Invalid Credentials")

    return render_template('login.html', form=form)



@app.route('/logout')
def logout():
    session.pop('email', None)
    return redirect(url_for('login'))
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)




