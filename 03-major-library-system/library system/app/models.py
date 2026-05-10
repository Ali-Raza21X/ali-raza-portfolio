from flask_sqlalchemy import SQLAlchemy
from app.extensions import db 
from flask_login import UserMixin


class Books(db.Model):
   id=db.Column(db.Integer,primary_key=True)
   title=db.Column(db.String(100),nullable=False)
   author=db.Column(db.String(100),nullable=False)
   year=db.Column(db.Integer,nullable=False)
   availability=db.Column(db.Boolean,default=True)
   def __repr__(self):
      return f"<Book {self.title} by {self.author} ({self.year})>"
  
class Users(db.Model,UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(255))
    role=db.Column(db.String(20),default='user')
    def __repr__(self):
        return self.name
    
    
    
class Borrow(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('users.id'))
    book_id=db.Column(db.Integer,db.ForeignKey('books.id'))
    issue_date=db.Column(db.Date)
    return_date=db.Column(db.Date,nullable=True)
    returned=db.Column(db.Boolean,default=False)
    book = db.relationship('Books',backref='borrowers')
    user = db.relationship('Users',backref='borrowers')
