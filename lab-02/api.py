from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher

app = Flask(__name__) 

caesar_cipher = CaesarCipher();
#Caesar
@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    try:
        data = request.get_json()
        plain_text = data.get('plain_text', '')
        key = data.get('key', '')
        if not plain_text or not key:
            return jsonify({'error': 'Vui lòng nhập nội dung and khóa'}), 400
        encrypted_text = caesar_cipher.encrypt_text(plain_text, key)
        return jsonify({'encrypted_message': encrypted_text})
    except ValueError:
        return jsonify({'error': 'Khóa Caesar phải là số nguyên.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    try:
        data = request.get_json()
        text = data.get('cipher_text', '')
        key = data.get('key', '')
        if not text or not key:
            return jsonify({'error': 'Vui lòng nhập nội dung and khóa'}), 400
        decrypted_text = caesar_cipher.decrypt_text(text, key)
        return jsonify({'decrypted_message': decrypted_text})
    except ValueError:
        return jsonify({'error': 'Khóa Caesar phải là số nguyên.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

#Vigenere
vigenere_cipher = VigenereCipher()
@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    try:
        data = request.get_json()
        plain_text = data.get('plain_text', '')
        key = data.get('key', '')
        encrypted_text = vigenere_cipher.encrypt_text(plain_text, key)
        return jsonify({'encrypted_message': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    try:
        data = request.get_json()
        cipher_text = data.get('cipher_text', '')
        key = data.get('key', '')
        decrypted_text = vigenere_cipher.decrypt_text(cipher_text, key)
        return jsonify({'decrypted_message': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Railfence
railfence_cipher = RailFenceCipher()
@app.route('/api/railfence/encrypt', methods=['POST'])
def railfence_encrypt():
    try:
        data = request.get_json()
        text = data.get('plain_text', '')
        key = data.get('key', '')
        encrypted_text = railfence_cipher.rail_fence_encrypt(text, key)
        return jsonify({'encrypted_message': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/railfence/decrypt', methods=['POST'])
def railfence_decrypt():
    try:
        data = request.get_json()
        text = data.get('cipher_text', '')
        key = data.get('key', '')
        decrypted_text = railfence_cipher.rail_fence_decrypt(text, key)
        return jsonify({'decrypted_message': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

#Playfair
playfair_cipher = PlayFairCipher()
@app.route('/api/playfair/creatematrix',methods=['POST'])
def playfair_creatematrix():
    try:
        data = request.json
        key = data.get('key', '')
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        return jsonify({"playfair_matrix":playfair_matrix})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    try:
        data = request.get_json()
        text = data.get('plain_text', '')
        key = data.get('key', '')
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        encrypted_text = playfair_cipher.playfair_encrypt(text, playfair_matrix, original_key=key)
        return jsonify({'encrypted_text': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    try:
        data = request.get_json()
        text = data.get('cipher_text', '')
        key = data.get('key', '')
        playfair_matrix = playfair_cipher.create_playfair_matrix(key)
        decrypted_text = playfair_cipher.playfair_decrypt(text, playfair_matrix, original_key=key)
        return jsonify({'decrypted_text': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400


#main function
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
