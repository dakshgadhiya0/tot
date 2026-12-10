from flask_wtf import FlaskForm
from flask import Flask,render_template
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import InputRequired,length,EqualTo

app=Flask(__name__)
app.config['SECRET_KEY']='secret key'

class SignUpForm(FlaskForm):
    username=StringField('Username',validators=[InputRequired("Username required"),length(min=5,max=25,message="Username must be in 5 to 25 characters")])
    password=PasswordField('Password',validators=[InputRequired("Password Required")])
    submit=SubmitField('Submit')

@app.route("/signup",methods=['GET','POST'])
def form():
    form=SignUpForm()

    if form.validate_on_submit():
        if(form.password.data=="1173"):
            return f'Sign Up Succesful for {form.username.data}'
        else:
            return f"Incorrect Password"
        
    return render_template('signup.html',form=form)

if __name__=='__main__':
    app.run(debug=True)