from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
# import sqlite3

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db=SQLAlchemy(app)


class Profile(db.Model):
    __tablename__='profile'
    id=db.Column(db.Integer,primary_key=True)
    f_name=db.Column(db.String(20),unique=False,nullable=False)
    l_name=db.Column(db.String(20),unique=False,nullable=False)
    age=db.Column(db.Integer,nullable=False)

    def __repr__(self):
        return f"Name: {self.f_name}, Age: {self.age}"

@app.route('/')
def index():
    profiles= Profile.query.all()
    return render_template('index.html',profiles=profiles)

@app.route('/add_data')
def add_data():
    return render_template('add_profile.html')
app.i = 1
@app.route('/add',methods=['POST'])
def profile():
    f_name=request.form.get('f_name')
    l_name=request.form.get('l_name')
    age=request.form.get('age')

    if f_name!='' and l_name!='' and age is not None:
        p=Profile(id=app.i,f_name=f_name,l_name=l_name,age=age)
        app.i+=1
        db.session.add(p)
        db.session.commit()
        return redirect('/')
    else:
        return redirect('/')

@app.route('/delete/<int:id>')
def erase(id):
    data=db.session.get(Profile,id)
    db.session.delete(data)
    db.session.commit()
    return redirect('/')

with app.app_context():
    db.create_all()

if __name__=='__main__':
    app.run(debug=True)