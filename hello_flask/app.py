from flask import flask
import redis

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379)

@app.route('/')
def welcome():
    return 'Welcome to Coderco Academy Challenge'

@app.route('/app')
def app():
    app = r.incr('visits')
    return f'This page has been visited {app} times.'

if __name__ == __main__:
    app.run(host='0.0.0.0', port 5001)
