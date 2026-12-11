from flask import Flask,render_template,request

app=Flask(__name__)

@app.route('/',methods=['GET'])
def index():
    return render_template('webform.html')

@app.route('/read-form',methods=['POST'])
def read_form():
    email=request.form.get("userEmail")
    password=request.form.get("userPassword")
    contact=request.form.get("userContact")
    gender=request.form.get("gender")

    newsletter="Yes" if request.form.get('newsletter') else "No"

    return{
        'email':email,
        'contact':contact,
        'gender':gender,
        'newsletter':newsletter,
        'message':'Form submitted successfully'
    }

if __name__=='__main__':
    app.run(debug=True)