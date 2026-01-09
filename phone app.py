from flask import Flask, render_template_string
import subprocess

app = Flask(__name__)

@app.route('/start')
def start():
    subprocess.Popen(["python3", "main.py"])
    return "Started robotic arm"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
