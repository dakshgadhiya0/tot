from flask import Flask,request

app=Flask(__name__)

@app.route('/query')
def query():
    name=request.args.get('name')
    lang= request.args.get("lang")
    level=request.args.get('level')    

    return f"Name is {name} Language is {lang}  Level is {level}"


@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        lang = request.form.get('lang')
        level=request.form.get('level')

        return f"<h1>Language is {lang}</h1><h1>Level is {level}"

    return """
    <form method='POST' action=''>
        Language: <input type='text' name='lang'>
        Level: <input type='int' name='level'>
        <input type='submit' value='submit'>
    </form>
    """
@app.route('/json',methods=['GET','POST'])
def json():
    data=request.get_json()

    lang=data["language"]
    level=data["level"]

    return f"langus{lang}{level}"

if __name__=='__main__':
    app.run(debug=True)