from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import date
from app.models import Users, Books, Borrow
from app.extensions import db, login_manager
from app.forms import LoginForm, RegisterForm

user_bp=Blueprint('user',__name__)

@login_manager.user_loader
def load_user(user_id):
    return Users.query.get(int(user_id))
#  admin check function 
def admin_only():
    if current_user.role != 'admin':
        abort(403)


@user_bp.route('/register',methods=['GET','POST'])
def register():
   form= RegisterForm()
   
   if form.validate_on_submit():
      name=form.name.data
      email=form.email.data
      password=form.password.data
      
      user=Users.query.filter_by(email=email).first()
      if user:
         flash("user alreadey registered to our system PLease login ")
         return redirect(url_for("user.login"))
      # pass hash
      hash_password=generate_password_hash(password)
      # create new user to store in to db
      new_user=Users(
         name=name,
         email=email,
         password=hash_password
      )
      
      db.session.add(new_user)
      db.session.commit()
      flash("you are registered successfully")
      return redirect(url_for('user.login'))
      
   return render_template('register.html',form=form)

@user_bp.route('/login',methods=['GET','POST'])
def login():
   form=LoginForm()
   
   if form.validate_on_submit():
      user=Users.query.filter_by(
      email=form.email.data
      ).first()
      
      # checking 
      if user and check_password_hash(user.password,form.password.data):
         login_user(user)
         flash("logged in successfully")
   #  is user is admin 
         if user.role=='admin':
            return redirect(url_for('admin.admin_dashboard'))
         return redirect(url_for('user.user_dashboard'))
      else:
         flash('Invalid email or password try again')

   return render_template('login.html',form=form)
 
@user_bp.route('/logout')
@login_required
def logout():
   
   logout_user()
   flash("you are logged out ")
   
   return redirect(url_for('user.login'))
 

# default route
@user_bp.route('/')
@user_bp.route('/user_dashboard')
@login_required
def user_dashboard():
    total_books=Books.query.count()
    my_active=Borrow.query.filter_by(
        user_id=current_user.id,
        returned=False
    ).count()
    return render_template('user_dashboard.html',total_books=total_books,my_active=my_active)


@user_bp.route('/viewbooks' )
def view_book():
      books=Books.query.all()
      return render_template('view_book.html',books=books)

@user_bp.route('/borrow/<int:book_id>')
@login_required
def borrow_book(book_id):

    book = Books.query.get(book_id)

    if book and book.availability:

        book.availability = False

        borrow = Borrow(
            user_id=current_user.id,
            book_id=book.id,
            issue_date=date.today(),
            returned=False
        )

        db.session.add(borrow)
        db.session.commit()

    return redirect(url_for('user.view_book'))


@user_bp.route('/return/<int:borrow_id>')
@login_required
def return_book(borrow_id):

    borrow = Borrow.query.get(borrow_id)

    if borrow and not borrow.returned:

        borrow.returned = True
        borrow.return_date = date.today()

        book = Books.query.get(borrow.book_id)
        book.availability = True

        db.session.commit()

    return redirect(url_for('user.my_books'))

@user_bp.route('/mybooks')
@login_required
def my_books():

    books = Borrow.query.filter_by(
        user_id=current_user.id,
        returned=False
    ).all()

    return render_template('my_books.html', books=books)
