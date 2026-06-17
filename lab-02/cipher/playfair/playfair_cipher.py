import re

class PlayFairCipher:
    def __init__(self) -> None:
        pass

    def validate_key(self, key, text=None):
        if key is None or key.strip() == "":
            raise ValueError("Key không được rỗng")

        # Chuẩn hóa: bỏ khoảng trắng, chuyển về chữ hoa
        key = key.strip().upper()

        # Kiểm tra chỉ chứa A-Z (không dấu, không số, không ký tự đặc biệt)
        if not re.fullmatch(r"[A-Z]+", key):
            raise ValueError("Key chỉ được chứa chữ cái A-Z (không dấu, không số, không ký tự đặc biệt)")
            
        if text:
            # Clean key and text to compare actual letters
            clean_key = "".join(c for c in key if c.isalpha())
            clean_text = "".join(c for c in text if c.isalpha())
            if len(clean_key) >= len(clean_text):
                raise ValueError("Độ dài key phải nhỏ hơn độ dài văn bản")

        return key

    def create_playfair_matrix(self, key):
        key = self.validate_key(key)

        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

        matrix = []

        for char in key + alphabet:
            if char not in matrix:
                matrix.append(char)

        playfair_matrix = [matrix[i:i + 5] for i in range(0, 25, 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        letter = letter.upper().replace("J", "I")

        for row in range(5):
            for col in range(5):
                if matrix[row][col] == letter:
                    return row, col

        raise ValueError(f"Không tìm thấy ký tự {letter} trong ma trận")

    def prepare_plain_text(self, plain_text):
        if plain_text is None or plain_text.strip() == "":
            raise ValueError("Plain text không được rỗng")

        plain_text = plain_text.upper().replace("J", "I")
        plain_text = ''.join(char for char in plain_text if char.isalpha())

        if plain_text == "":
            raise ValueError("Plain text phải chứa ít nhất một chữ cái")

        prepared_text = ""
        i = 0

        while i < len(plain_text):
            first_char = plain_text[i]

            if i + 1 < len(plain_text):
                second_char = plain_text[i + 1]

                if first_char == second_char:
                    prepared_text += first_char + "X"
                    i += 1
                else:
                    prepared_text += first_char + second_char
                    i += 2
            else:
                prepared_text += first_char + "X"
                i += 1

        return prepared_text

    def prepare_cipher_text(self, cipher_text):
        if cipher_text is None or cipher_text.strip() == "":
            raise ValueError("Cipher text không được rỗng")

        cipher_text = cipher_text.upper().replace("J", "I")
        cipher_text = ''.join(char for char in cipher_text if char.isalpha())

        if cipher_text == "":
            raise ValueError("Cipher text phải chứa ít nhất một chữ cái")

        if len(cipher_text) % 2 != 0:
            raise ValueError("Cipher text phải có số lượng ký tự chẵn")

        return cipher_text

    def playfair_encrypt(self, plain_text, matrix, original_key=None):
        if original_key:
            self.validate_key(original_key, plain_text)
        plain_text = self.prepare_plain_text(plain_text)
        encrypted_text = ""

        for i in range(0, len(plain_text), 2):
            pair = plain_text[i:i + 2]

            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                encrypted_text += matrix[row1][(col1 + 1) % 5]
                encrypted_text += matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:
                encrypted_text += matrix[(row1 + 1) % 5][col1]
                encrypted_text += matrix[(row2 + 1) % 5][col2]
            else:
                encrypted_text += matrix[row1][col2]
                encrypted_text += matrix[row2][col1]

        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix, original_key=None):
        if original_key:
            self.validate_key(original_key, cipher_text)
        cipher_text = self.prepare_cipher_text(cipher_text)
        decrypted_text = ""

        for i in range(0, len(cipher_text), 2):
            pair = cipher_text[i:i + 2]

            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                decrypted_text += matrix[row1][(col1 - 1) % 5]
                decrypted_text += matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:
                decrypted_text += matrix[(row1 - 1) % 5][col1]
                decrypted_text += matrix[(row2 - 1) % 5][col2]
            else:
                decrypted_text += matrix[row1][col2]
                decrypted_text += matrix[row2][col1]

        return self.remove_padding_x(decrypted_text)

    def remove_padding_x(self, text):
        result = ""
        i = 0

        while i < len(text):
            if (
                i + 2 < len(text)
                and text[i] == text[i + 2]
                and text[i + 1] == "X"
            ):
                result += text[i]
                i += 2
            else:
                result += text[i]
                i += 1

        if result.endswith("X"):
            result = result[:-1]

        return result