class CustomWSGIMiddleware:
    def __init__(self,app):
        self.app=app

    def __call__(self,environ,start_response):
        print(f'Incoming Request: {environ['REQUEST_METHOD']}{environ['PATH_INFO']}')

        response=self.app(environ,start_response)
        return response

from flask import Flask

app=Flask(__name__)
app.wsgi_app=CustomWSGIMiddleware(app.wsgi_app)

@app.route('/')
def home():
    return 'Hello, WSGI Middleware!'

if __name__=='__main__':
    app.run(debug=True)