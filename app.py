from flask import Flask
import datetime
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return {
        'message': 'Hello from Docker!',
        'time': datetime.datetime.now().isoformat(),
        'container': os.uname().nodename if hasattr(os, 'uname') else 'Docker Container'
    }

@app.route('/health')
def health():
    return {'status': 'healthy'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)