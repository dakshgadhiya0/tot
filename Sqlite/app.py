from flask import Flask,render_template,request
import sqlite3

app=Flask(__name__)

@app.route('/')
@app.route('/home')
def index():
    return render_template('index.html')

connect=sqlite3.connect('database.db')
connect.execute('''
        CREATE TABLE IF NOT EXISTS PARTICIPANTS(
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        city TEXT NOT NULL,
        country TEXT NOT NULL,
        phone TEXT NOT NULL
        )
    ''')

@app.route('/join',methods=['GET','POST'])
def join():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        city=request.form['city']
        country=request.form['country']
        phone=request.form['phone']

        with sqlite3.connect('database.db') as users:
            cursor=users.cursor()
            cursor.execute("INSERT INTO PARTICIPANTS VALUES (?,?,?,?,?)",(name,email,city,country,phone))
            users.commit()

        return render_template('index.html',message='Registration Successful')
    else:
        return render_template('join.html')

@app.route('/participant')
def participants():
    connect=sqlite3.connect('database.db')
    cursor=connect.cursor()
    cursor.execute('SELECT * FROM PARTICIPANTS')

    data=cursor.fetchall()
    connect.close()
    return render_template('participants.html',data=data)

if __name__=='__main__':
    app.run(debug=True)