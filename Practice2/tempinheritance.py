from flask import Flask,render_template

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route("/cssimg")
def css():
    return render_template("p1.html",message="Hello")

if __name__=='__main__':
    app.run(debug=True)