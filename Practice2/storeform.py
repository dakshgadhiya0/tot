from flask_wtf import FlaskForm
from flask import Flask,render_template,redirect,url_for
from wtforms import StringField,IntegerField,DecimalField,PasswordField,SubmitField,SelectField,RadioField
from wtforms.validators import InputRequired,length

app=Flask(__name__)
app.config['SECRET_KEY']='secret key'
items=[]

class SignUpForm(FlaskForm):
    username=StringField('Username',validators=[InputRequired(),length(min=5,max=25,message="Username must be in 5 to 25 characters")])
    password=PasswordField('Password',validators=[InputRequired()])
    submit=SubmitField('Submit')

class ItemsForm(FlaskForm):
    itemname=StringField('Item name', validators=[InputRequired()])
    type=RadioField("Type",choices=[('grocery','Grocery'),('cosmetics','Cosmetics'),("electric","Electric"),('fashion','Fashion'),('other','Other')],validators=[InputRequired()])
    price=IntegerField('Price',validators=[InputRequired()])
    qty=IntegerField('Quantity',validators=[InputRequired()])
    submit=SubmitField("Submit")

@app.route('/',methods=['GET','POST'])
def signupform():
    form=SignUpForm()
    if form.validate_on_submit():
        if form.password.data=="123":
            return redirect(url_for('storepage'))
        else:
            return "Incorrect password try again<br/><br/><a href='/'><button>Go back</button></a>"

    return render_template('signup.html',form=form)

@app.route("/store",methods=['GET','POST'])
def storepage():
    return"""<a href="/additems"><button>Add Items</button></a>
    <a href="/viewitems"><button>View Items</button></a>"""


@app.route('/additems',methods=['GET','POST'])
def itemform():
    form=ItemsForm()

    if form.validate_on_submit():
        item={'itemname':form.itemname.data,
              'type':form.type.data,
              'price':form.price.data,
              'qty':form.qty.data
              }
        items.append(item)
        
    return render_template('items.html',form=form)

@app.route('/viewitems')
def viewitems():
    return render_template('viewitems.html',items=items)

if __name__=='__main__':
    app.run(debug=True)