from flask import Flask, render_template,request
import pyjokes
app=Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():
    joke=None
    if request.method=='POST':
        joke=pyjokes.get_joke()
        
    return render_template('index.html',jokes=joke)

    
if __name__== "__main__":
        app.run(debug=True)
        

from flask import Flask, render_template,request
import pyjokes
app=Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():
    joke=None
    if request.method=='POST':
        joke=pyjokes.get_joke()
        
    return render_template('index.html',jokes=joke)

    
if __name__== "__main__":
        app.run(debug=True)
        

