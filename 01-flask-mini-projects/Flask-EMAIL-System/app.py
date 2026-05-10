from flask import Flask, render_template,redirect,request,flash
from flask_mail import Mail,Message
from dotenv import load_dotenv
import os


app=Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
load_dotenv()
app.config["MAIL_SERVER"]=os.getenv('MAIL_SERVER')
app.config["MAIL_PORT"]=int(os.getenv('MAIL_PORT'))
app.config["MAIL_USERNAME"]=os.getenv('MAIL_USERNAME')
app.config["MAIL_PASSWORD"]=os.getenv('MAIL_PASSWORD')
app.config["MAIL_USE_TLS"] = os.getenv("MAIL_USE_TLS") == "True"
app.config["MAIL_USE_SSL"] = os.getenv("MAIL_USE_SSL") == "True"
app.config["MAIL_DEBUG"] = False

mail=Mail(app)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/send',methods=['GET','POST'])
def index():
   if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        message=request.form['message']
        msg = Message(
    'Message from website',
    sender=os.getenv("MAIL_USERNAME"),
    recipients=[os.getenv("MAIL_RECIPIENT")]
)
        msg.body=f"Name:{name}\n Email:{email}\n Message:{message}"
        try:
          mail.send(msg)
          flash("email sended successfullly")
        except Exception as e:
             print("error",e)
        
   return redirect('/')

if __name__=="__main__":
    app.run(debug=True)
