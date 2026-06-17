from flask import Flask, jsonify, render_template, request, send_from_directory
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.playfair import PlayFairCipher
from cipher.railfence import RailFenceCipher
import os
from werkzeug.utils import secure_filename
import steganography


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
ALLOWED_EXT = {'.png', '.jpg', '.jpeg'}

# --------------------- MAIN ROUTE ---------------------
@app.route("/")
def home():
    return render_template('index.html')
# --------------------- ROUTES CAESAR ---------------------
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/caesar/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form.get('inputPlainText', '')
    key = request.form.get('inputKeyPlain', '')

    if not text:
        return render_template('caesar.html', error="Vui lòng nhập nội dung cần mã hóa.", text=text, key=key)
    if not key:
        return render_template('caesar.html', error="Vui lòng nhập khóa.", text=text, key=key)

    try:
        key_int = int(key)
        if not (1 <= key_int <= 25):
            return render_template('caesar.html', error="Khóa Caesar phải nằm trong khoảng từ 1 đến 25.", text=text, key=key)

        caesar = CaesarCipher()
        encrypted_text = caesar.encrypt_text(text, key_int)

        return render_template('caesar.html', text=text, key=key, encrypted_text=encrypted_text)

    except ValueError:
        return render_template('caesar.html', error="Khóa Caesar phải là số nguyên.", text=text, key=key)

@app.route("/caesar/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form.get('inputCipherText', '')
    key = request.form.get('inputKeyCipher', '')

    if not text:
        return render_template('caesar.html', error="Vui lòng nhập nội dung cần giải mã.", text=text, key=key)
    if not key:
        return render_template('caesar.html', error="Vui lòng nhập khóa.", text=text, key=key)

    try:
        key_int = int(key)
        if not (1 <= key_int <= 25):
            return render_template('caesar.html', error="Khóa Caesar phải nằm trong khoảng từ 1 đến 25.", text=text, key=key)

        caesar = CaesarCipher()
        decrypted_text = caesar.decrypt_text(text, key_int)

        return render_template('caesar.html', text=text, key=key, decrypted_text=decrypted_text)

    except ValueError:
        return render_template('caesar.html', error="Khóa Caesar phải là số nguyên.", text=text, key=key)


# --------------------- ROUTES VIGENERE ---------------------
@app.route("/vigenere")
def vigenere():
    return render_template('vigenere.html')


@app.route("/vigenere/encrypt", methods=['POST'])
def vigenere_encrypt():
    text = request.form.get('inputPlainText', '')
    key = request.form.get('inputKeyPlain', '')

    try:
        vigenere = VigenereCipher()
        encrypted_text = vigenere.encrypt_text(text, key)

        return render_template('vigenere.html', text=text, key=key, encrypted_text=encrypted_text)

    except ValueError as e:
        return render_template('vigenere.html', error=str(e), text=text, key=key)


@app.route("/vigenere/decrypt", methods=['POST'])
def vigenere_decrypt():
    text = request.form.get('inputCipherText', '')
    key = request.form.get('inputKeyCipher', '')

    try:
        vigenere = VigenereCipher()
        decrypted_text = vigenere.decrypt_text(text, key)

        return render_template('vigenere.html', text=text, key=key, decrypted_text=decrypted_text)

    except ValueError as e:
        return render_template('vigenere.html', error=str(e), text=text, key=key)


# --------------------- ROUTES PLAYFAIR ---------------------
@app.route("/playfair")
def playfair():
    return render_template('playfair.html')


@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():
    try:
        data = request.json
        key = data.get('key', '')

        playfair_cipher = PlayFairCipher()
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)

        return jsonify({"playfair_matrix": playfair_matrix})

    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/playfair/encrypt", methods=['POST'])
def playfair_encrypt():
    text = request.form.get('inputPlainText', '')
    key = request.form.get('inputKeyPlain', '')

    playfair_cipher = PlayFairCipher()

    try:
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        encrypted_text = playfair_cipher.playfair_encrypt(text, playfair_matrix, original_key=key)

        return render_template('playfair.html', text=text, key=key, encrypted_text=encrypted_text)

    except ValueError as e:
        return render_template('playfair.html', error=str(e), text=text, key=key)


@app.route("/playfair/decrypt", methods=['POST'])
def playfair_decrypt():
    text = request.form.get('inputCipherText', '')
    key = request.form.get('inputKeyCipher', '')

    playfair_cipher = PlayFairCipher()

    try:
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        decrypted_text = playfair_cipher.playfair_decrypt(text, playfair_matrix, original_key=key)

        return render_template('playfair.html', text=text, key=key, decrypted_text=decrypted_text)

    except ValueError as e:
        return render_template('playfair.html', error=str(e), text=text, key=key)


# --------------------- ROUTES RAILFENCE ---------------------
@app.route("/railfence")
def railfence():
    return render_template('railfence.html')

@app.route("/railfence/encrypt", methods=['POST'])
def railfence_encrypt():
    text = request.form.get('inputPlainText', '')
    key = request.form.get('inputKeyPlain', '')

    railfence = RailFenceCipher()

    try:
        encrypted_text = railfence.rail_fence_encrypt(text, key)

        return render_template('railfence.html', text=text, key=key, encrypted_text=encrypted_text)

    except ValueError as e:
        return render_template('railfence.html', error=str(e), text=text, key=key)

@app.route("/railfence/decrypt", methods=['POST'])
def railfence_decrypt():
    text = request.form.get('inputCipherText', '')
    key = request.form.get('inputKeyCipher', '')

    railfence = RailFenceCipher()

    try:
        decrypted_text = railfence.rail_fence_decrypt(text, key)

        return render_template('railfence.html', text=text, key=key, decrypted_text=decrypted_text)

    except ValueError as e:
        return render_template('railfence.html', error=str(e), text=text, key=key)


# --------------------- API JSON ENDPOINTS FOR MODALS ---------------------
@app.route('/api/caesar', methods=['POST'])
def api_caesar():
    data = request.json or {}
    action = data.get('action')
    text = data.get('text', '')
    key = data.get('key', '')
    if action not in ('encrypt', 'decrypt'):
        return jsonify({'error': 'Invalid action'}), 400
    # Backend validation: key must be integer
    if key is None or str(key).strip() == '':
        return jsonify({'error': 'Key Caesar phải là số nguyên'}), 400
    try:
        key_int = int(str(key).strip())
    except ValueError:
        return jsonify({'error': 'Key Caesar phải là số nguyên'}), 400

    # enforce same range as template routes
    if not (1 <= key_int <= 25):
        return jsonify({'error': 'Khóa Caesar phải nằm trong khoảng từ 1 đến 25.'}), 400

    try:
        caesar = CaesarCipher()
        if action == 'encrypt':
            res = caesar.encrypt_text(text, key_int)
        else:
            res = caesar.decrypt_text(text, key_int)
        return jsonify({'result': res})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/vigenere', methods=['POST'])
def api_vigenere():
    data = request.json or {}
    action = data.get('action')
    text = data.get('text', '')
    key = data.get('key', '')
    try:
        v = VigenereCipher()
        if action == 'encrypt':
            res = v.encrypt_text(text, key)
        else:
            res = v.decrypt_text(text, key)
        return jsonify({'result': res})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/playfair', methods=['POST'])
def api_playfair():
    data = request.json or {}
    action = data.get('action')
    text = data.get('text', '')
    key = data.get('key', '')
    try:
        p = PlayFairCipher()
        # backend validation: key must be valid and shorter than plaintext (letters only)
        # prepare cleaned versions
        if key is None or str(key).strip() == '':
            return jsonify({'error': 'Key không được rỗng'}), 400
        key_alpha = ''.join(c for c in str(key) if c.isalpha())
        plain_alpha = ''.join(c for c in str(text) if c.isalpha())
        if key_alpha == '':
            return jsonify({'error': 'Key chỉ được chứa chữ cái A-Z hoặc a-z'}), 400
        if plain_alpha == '':
            return jsonify({'error': 'Plain text không hợp lệ'}), 400
        if len(key_alpha) >= len(plain_alpha):
            return jsonify({'error': 'Độ dài key phải nhỏ hơn độ dài plaintext.'}), 400

        matrix = p.create_playfair_matrix(key)
        if action == 'encrypt':
            res = p.playfair_encrypt(text, matrix)
        else:
            res = p.playfair_decrypt(text, matrix)
        return jsonify({'result': res})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/railfence', methods=['POST'])
def api_railfence():
    data = request.json or {}
    action = data.get('action')
    text = data.get('text', '')
    key = data.get('key', '')
    try:
        r = RailFenceCipher()
        if action == 'encrypt':
            res = r.rail_fence_encrypt(text, key)
        else:
            res = r.rail_fence_decrypt(text, key)
        return jsonify({'result': res})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


# --------------------- STEGANOGRAPHY ROUTES ---------------------
def allowed_file(filename):
    return os.path.splitext(filename)[1].lower() in ALLOWED_EXT


@app.route('/steg/encode', methods=['POST'])
def steg_encode():
    if 'image' not in request.files:
        return jsonify({'error': 'Chưa chọn ảnh'}), 400
    file = request.files['image']
    message = request.form.get('message', '')
    if file.filename == '' or not file:
        return jsonify({'error': 'Chưa chọn ảnh'}), 400
    if not message:
        return jsonify({'error': 'Nội dung không được để trống'}), 400
    if not allowed_file(file.filename):
        return jsonify({'error': 'Định dạng file không hợp lệ'}), 400

    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(input_path)
    out_name = f"encoded_{filename.rsplit('.',1)[0]}.png"
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], out_name)
    try:
        steganography.encode_image(input_path, message, output_path)
        return jsonify({'output': f'/static/uploads/{out_name}'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/steg/decode', methods=['POST'])
def steg_decode():
    if 'image' not in request.files:
        return jsonify({'error': 'Chưa chọn ảnh'}), 400
    file = request.files['image']
    if file.filename == '' or not file:
        return jsonify({'error': 'Chưa chọn ảnh'}), 400
    if not allowed_file(file.filename):
        return jsonify({'error': 'Định dạng file không hợp lệ'}), 400

    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(input_path)
    try:
        message = steganography.decode_image(input_path)
        if not message:
            return jsonify({'error': 'Không tìm thấy dữ liệu trong ảnh'}), 404
        return jsonify({'message': message}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500






# --------------------- MAIN FUNCTION ---------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)