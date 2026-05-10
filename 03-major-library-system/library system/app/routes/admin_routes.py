from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import date
from app.models import Users, Books, Borrow
from app.extensions import db, login_manager
from app.forms import AddForm

admin_bp=Blueprint('admin',__name__)

@login_manager.user_loader
def load_user(user_id):
    return Users.query.get(int(user_id))
#  admin check function 
def admin_only():
    if current_user.role != 'admin':
        abort(403)

@admin_bp.route('/addbook',methods=['POST','GET'])
@login_required
def add_book():
   admin_only()
   form=AddForm()
   if form.validate_on_submit():
      new_book=Books( 
       title=form.book_name.data,  
       author=form.book_writer.data,
       year=form.published_year.data,
       availability=True
      )
      db.session.add(new_book)
      db.session.commit()

      return redirect(url_for('admin.admin_dashboard'))
   return render_template('add_book.html',form=form)


@admin_bp.route('/delete/<int:book_id>')
@login_required
def delete_book(book_id):
    admin_only()
    book=Books.query.get(book_id)
    if not book:
        return redirect(url_for('user.view_book'))    
    already_borrowed=Borrow.query.filter_by(book_id=book_id,returned=False).first()
    if already_borrowed:
        flash("cannot delete, this book is borrowed")
        return redirect(url_for('user.view_book'))    
    db.session.delete(book)
    db.session.commit()
    flash('Book deleted successfully')
    return redirect(url_for('user.view_book'))    



# access checking full control
@admin_bp.route('/admin-dashboard')
@login_required
def admin_dashboard():
    admin_only()

    total_books=Books.query.count()
    total_users=Users.query.count()
    active_borrows=Borrow.query.filter_by(returned=False).count()
    available_books = Books.query.filter_by(availability=True).count()
    return render_template('admin_dashboard.html',total_books=total_books,
    total_users=total_users,
    active_borrows=active_borrows,available_books=available_books
    )

@admin_bp.route('/borrowers')
@login_required
def borrowers_list():
    admin_only()

    records = Borrow.query.all()
    return render_template('borrowers.html', records=records)

