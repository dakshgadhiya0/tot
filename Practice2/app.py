from flask import Flask,url_for,render_template,request

app=Flask(__name__)

def profile(username):
    return f"Welcome {username}"

app.add_url_rule("/user/<username>","profile",profile)

@app.route("/")
def index():
    return render_template('temp.html')

@app.route("/passing", methods=["GET","POST"])
def display():
    if request.method=="POST":
        name=request.form.get("name")
        email=request.form.get("email")
        phone=request.form.get("phone")

        result=request.form
        return render_template('result_data.html',result=result)

if __name__=='__main__':
    app.run(debug=True)