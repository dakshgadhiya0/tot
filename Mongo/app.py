from flask import Flask,request
from pymongo import MongoClient

app=Flask(__name__)

client=MongoClient('mongodb://localhost:27017')
db=client['demo']
collection=db['data']


@app.route('/')
def hello_world():
    return 'hello'


@app.route('/add_data',methods=['POST'])
def add_data():
    data=request.json

    if not data:
        return 'Invalid JSON data',400

    collection.insert_one(data)
    return 'Data added to MongoDB'
