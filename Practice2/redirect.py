from flask import Flask,redirect,request,url_for,render_template

app=Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST' and request.form.get("username")=="admin":
        return redirect(url_for("success"))
    return redirect(url_for("index"))

@app.route('/success')
def success():
    return 'Login Successful'

if __name__=='__main__':
    app.run(debug=True)
