from flask import Flask,render_template,request

app=Flask(__name__)

@app.route('/', methods=['GET','POST'])
def user():
    if request.method=='POST':
        fname=request.form.get('fname')
        lname=request.form.get('lname')

        return f'Your name is {fname} {lname}'
    return render_template('form.html')

if __name__=='__main__':
    app.run(debug=True)