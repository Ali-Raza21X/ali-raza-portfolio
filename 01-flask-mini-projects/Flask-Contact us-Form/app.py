from flask import Flask, render_template,redirect,url_for
from forms import contactForm
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

app.config['SECRET_KEY'] = '1234'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True,)   
    name=db.Column(db.String(100),nullable=False)
    email=db.Column(db.String(100),nullable=False)
    message=db.Column(db.String(100),nullable=False)

@app.route("/", methods=["GET", "POST"])
def index():
    cform = contactForm()
    if cform.validate_on_submit():
        user=User(
        name=cform.name.data,
        email=cform.email.data,
        message=cform.message.data
    )    
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('dashboard'))   
    else:
     return render_template("index.html", form=cform)

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/users')
def users():
    users=User.query.all()
    return render_template('users.html',users=users)
if __name__ == "__main__":
    with app.app_context():
      db.create_all()
    app.run(debug=True)
    
    
    