from flask import Flask,render_template,request,redirect,url_for
import psycopg2

app=Flask(__name__)

conn=psycopg2.connect(database='flask_db',user='postgres',password='root',host='localhost',port='5432')

cur=conn.cursor()

cur.execute('''
            CREATE TABLE IF NOT EXISTS products(
            id int PRIMARY KEY,
            name varchar(100),
            price float
            );''')

conn.commit()

@app.route('/')
def index():
    cur.execute('''SELECT * FROM products''')
    data=cur.fetchall()

    return render_template('index.html',data=data)

@app.route('/create',methods=['GET','POST'])
def create():
    id=request.form['id']
    name=request.form['name']
    price=request.form['price']

    cur.execute(
        '''INSERT INTO products \
            VALUES (%s,%s,%s)''',(id,name,price)
    )
    conn.commit()

    return redirect(url_for('index'))

@app.route('/update',methods=['POST'])
def update():
    name=request.form['name']
    price=request.form['price']
    id=request.form['id']

    cur.execute(
        '''UPDATE products SET name=%s,
        price=%s WHERE id=%s''',(name,price,id)
    )
    conn.commit()

    return redirect(url_for('index'))

@app.route('/delete',methods=['POST'])
def delete():
    id=request.form['id']

    cur.execute(f'''DELETE FROM products WHERE id={id}''')
    conn.commit()

    return redirect(url_for('index'))

if __name__=='__main__':
    app.run(debug=True)