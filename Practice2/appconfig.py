from flask import Flask
from datetime import timedelta

app=Flask(__name__)

app.config['COMPANY_NAME']='harvey'
app.config['ITEMS_PER_PAGE']=20

app.config['SQLALCHEMY_DATABASE_URI']='postgresql://postgres:admin@localhost/mydb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

app.config['SESSION_TYPE']='filesystem'
app.config['PERMANENT_SESSION_LIFETIME']=timedelta(days=1)

app.config['JSON_SORT_KEYS']=False
app.config['JSONIFY_PRETTYPRINT_REGULAR']=True

app.config.from_pyfile('config.py')

