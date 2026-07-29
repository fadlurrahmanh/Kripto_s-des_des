from flask import Flask, render_template, request, jsonify
from crypto_logic import sdes, des

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/sdes', methods=['POST'])
def process_sdes():
    data = request.json
    text = data.get('text', '').strip()
    key = data.get('key', '').strip()
    mode = data.get('mode', 'encrypt')

    if len(text) != 8 or len(key) != 10:
        return jsonify({'error': 'Input harus 8-bit text dan 10-bit key'}), 400

    if mode == 'encrypt':
        result = sdes.encrypt(text, key)
    else:
        result = sdes.decrypt(text, key)

    return jsonify(result)

@app.route('/api/des', methods=['POST'])
def process_des():
    data = request.json
    text = data.get('text', '').strip()
    key = data.get('key', '').strip()
    mode = data.get('mode', 'encrypt')

    if len(text) != 64 or len(key) != 64:
        return jsonify({'error': 'Input harus 64-bit biner (teks dan kunci)'}), 400

    if mode == 'encrypt':
        result = des.encrypt(text, key)
    else:
        result = des.decrypt(text, key)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)