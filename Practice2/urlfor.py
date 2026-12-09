from flask import Flask,redirect,url_for,abort

app=Flask(__name__)

@app.route('/admin')
def hello_admin():
    return 'Hello Admin'

@app.route('/guest/<guest>')
def hello_guest(guest):
    return f"Hello {guest} as guest"

@app.route('/user/<name>')
def hello_user(name):
    if name=='admin':
        return redirect(url_for('hello_admin'))
    else:
        return redirect(url_for("hello_guest",guest=name))


@app.route("/<uname>")
def func(uname):
    if uname[0].isdigit():
        abort(400)
    return f'Good morning {uname}'

if __name__=='__main__':
    app.run(debug=True,port=8001)