import render_template
from flask import Flask, request, jsonify, render_template
from actions.restartACT import restart_pc
from actions.shutdownACT import shutdown_pc
from actions.testIFActive import test
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

#home route
@app.route('/')
def home_page():
    return render_template('menu.html')
#shutdown route
@app.route('/shutdown', methods=['GET'])
def shutdown():
    return shutdown_pc()
#restart route
@app.route('/restart', methods=['GET'])
def restart():
    return restart_pc()
#test online status route
@app.route('/testOnline', methods=['GET'])
def test_online():
    return test()
#WI-FI Stutter
@app.route('/wifiStutter', methods = ['GET'])
def wifi_stutter():
    return {"status": "WiFi Stutter command executed"}, 200
#WI-FI Fix
@app.route('/wifiStutterStop', methods = ['GET'])
def wifi_stutter_stop():
    return {"status": "WiFi Stutter Stop command executed"}, 200


if __name__ == '__main__':
    print("Server is waiting on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=os.getenv("DEBUG"))