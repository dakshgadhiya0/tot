from flask import Flask,request,url_for,render_template

app=Flask(__name__)

@app.route('/contact/<role>')
def contact(role):
    return render_template('contact.html',role=role)

if __name__=='__main__':
    app.run(debug=True)