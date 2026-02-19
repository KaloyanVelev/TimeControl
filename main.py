import render_template
from flask import Flask, request, jsonify, render_template
from actions.restartACT import restart_pc
from actions.shutdownACT import shutdown_pc
from actions.testIFActive import test

app = Flask(__name__)


@app.route('/')
def home_page():
    return render_template('menu.html')

@app.route('/shutdown', methods=['GET'])
def shutdown():
    return shutdown_pc()
@app.route('/restart', methods=['GET'])
def restart():
    return restart_pc()
@app.route('/testOnline', methods=['GET'])
def testingOnline():
    return test()


if __name__ == '__main__':
    print("Server is waiting on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)