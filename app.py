from flask import Flask, render_template, jsonify, request

app = Flask(__name__, template_folder='templates')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/echo', methods=['POST'])
def echo():
    data = request.get_json() or {}
    return jsonify({'received': data})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
