from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher

app = Flask(__name__)

# Instances
caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()

# Caesar
@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    try:
        data = request.get_json()
        plain_text = data.get('plain_text', '')
        key = data.get('key', '')
        encrypted_text = caesar_cipher.encrypt_text(plain_text, key)
        return jsonify({'encrypted_message': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    try:
        data = request.get_json()
        cipher_text = data.get('cipher_text', '')
        key = data.get('key', '')
        decrypted_text = caesar_cipher.decrypt_text(cipher_text, key)
        return jsonify({'decrypted_message': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Vigenere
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
@app.route('/api/railfence/encrypt', methods=['POST'])
def railfence_encrypt():
    try:
        data = request.get_json()
        plain_text = data.get('plain_text', '')
        key = data.get('key', '')
        encrypted_text = railfence_cipher.rail_fence_encrypt(plain_text, key)
        return jsonify({'encrypted_message': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/railfence/decrypt', methods=['POST'])
def railfence_decrypt():
    try:
        data = request.get_json()
        cipher_text = data.get('cipher_text', '')
        key = data.get('key', '')
        decrypted_text = railfence_cipher.rail_fence_decrypt(cipher_text, key)
        return jsonify({'decrypted_message': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Playfair
@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    try:
        data = request.get_json()
        plain_text = data.get('plain_text', '')
        key = data.get('key', '')
        
        # Validation: Key length < Plain text length
        clean_key = "".join(c for c in key if c.isalpha())
        clean_text = "".join(c for c in plain_text if c.isalpha())
        if len(clean_key) >= len(clean_text):
            raise ValueError("Độ dài key phải nhỏ hơn độ dài của plain text")
            
        matrix = playfair_cipher.create_playfair_matrix(key)
        encrypted_text = playfair_cipher.playfair_encrypt(plain_text, matrix)
        return jsonify({'encrypted_message': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    try:
        data = request.get_json()
        cipher_text = data.get('cipher_text', '')
        key = data.get('key', '')
        
        # Validation: Key length < Cipher text length
        clean_key = "".join(c for c in key if c.isalpha())
        clean_text = "".join(c for c in cipher_text if c.isalpha())
        if len(clean_key) >= len(clean_text):
            raise ValueError("Độ dài key phải nhỏ hơn độ dài của cipher text")
            
        matrix = playfair_cipher.create_playfair_matrix(key)
        decrypted_text = playfair_cipher.playfair_decrypt(cipher_text, matrix)
        return jsonify({'decrypted_message': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
