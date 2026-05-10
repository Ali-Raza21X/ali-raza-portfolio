from flask import Flask,render_template,redirect,request,url_for
from flask_sqlalchemy import SQLAlchemy
 
app=Flask(__name__)
# database configration
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///db.sqlite'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# instace of db with app or connection of db to app
db= SQLAlchemy(app)

#  to create colums crete class
#her db.model is parent class we are inherting it 
class Todo(db.Model):
    task_id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(200),unique=True ,nullable=False)
    done=db.Column(db.Boolean)
    def __repr__(self):
        return f"<Todo {self.task_id}: {self.name}, Done={self.done}>"
    # Create tables

@app.route('/')
def index():
    todo_display=Todo.query.all()
    return render_template('index.html',todo_display=todo_display)

@app.route('/add',methods=['POST'])
def add():
        name=request.form.get("name")
        new_task=Todo(name=name,done=False)
        db.session.add(new_task)
        db.session.commit()
        return redirect(url_for('index'))

@app.route('/update/<int:todo_id>')
def update(todo_id):
    todo=Todo.query.get(todo_id)
    if todo:
        todo.done=not todo.done
        db.session.commit()
        
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    todo=Todo.query.get(todo_id)
    if todo:
        db.session.delete(todo)
        db.session.commit()
        
    return redirect(url_for('index'))


    

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)