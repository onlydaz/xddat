import re

class VigenereCipher:
    def __init__(self):
        pass

    def validate_key(self, key, text):
        if key is None or key.strip() == "":
            raise ValueError("Key không được rỗng")

        # Chuẩn hóa: bỏ khoảng trắng, chuyển về chữ hoa
        key = key.strip().upper()

        # Chỉ cho phép A-Z, không dấu, không số, không ký tự đặc biệt
        if not re.fullmatch(r"[A-Z]+", key):
            raise ValueError("Key chỉ được chứa chữ cái A-Z (không dấu, không số, không ký tự đặc biệt)")

        if text and len(key) >= len(text):
            raise ValueError("Độ dài key phải nhỏ hơn độ dài văn bản")

        return key

    def validate_plain_text(self, plain_text):
        if plain_text is None or plain_text.strip() == "":
            raise ValueError("Plain text không được rỗng")

    def validate_cipher_text(self, cipher_text):
        if cipher_text is None or cipher_text.strip() == "":
            raise ValueError("Cipher text không được rỗng")

    def encrypt_text(self, plain_text, key):
        key = self.validate_key(key, plain_text)
        self.validate_plain_text(plain_text)

        encrypted_text = ""
        key_index = 0

        for char in plain_text:
            if char.isascii() and char.isalpha():
                key_shift = ord(key[key_index % len(key)].upper()) - ord('A')

                if char.isupper():
                    encrypted_text += chr(
                        (ord(char) - ord('A') + key_shift) % 26 + ord('A')
                    )
                else:
                    encrypted_text += chr(
                        (ord(char) - ord('a') + key_shift) % 26 + ord('a')
                    )

                key_index += 1
            else:
                encrypted_text += char

        return encrypted_text

    def decrypt_text(self, encrypted_text, key):
        key = self.validate_key(key, encrypted_text)
        self.validate_cipher_text(encrypted_text)

        decrypted_text = ""
        key_index = 0

        for char in encrypted_text:
            if char.isascii() and char.isalpha():
                key_shift = ord(key[key_index % len(key)].upper()) - ord('A')

                if char.isupper():
                    decrypted_text += chr(
                        (ord(char) - ord('A') - key_shift) % 26 + ord('A')
                    )
                else:
                    decrypted_text += chr(
                        (ord(char) - ord('a') - key_shift) % 26 + ord('a')
                    )

                key_index += 1
            else:
                decrypted_text += char

        return decrypted_text