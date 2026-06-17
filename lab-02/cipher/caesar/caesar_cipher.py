from cipher.caesar import ALPHABET

class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET
        self.alphabet_len = len(self.alphabet)

    def validate_key(self, key: int):
        if not (1 <= key <= 25):
            raise ValueError("Key phải nằm trong khoảng từ 1 đến 25")

    def encrypt_text(self, text: str, key: int) -> str:
        key = int(key)
        self.validate_key(key)

        encrypted_text = []

        for letter in text:
            if letter.upper() in self.alphabet:
                letter_index = self.alphabet.index(letter.upper())
                output_index = (letter_index + key) % self.alphabet_len
                output_letter = self.alphabet[output_index]

                encrypted_text.append(
                    output_letter if letter.isupper()
                    else output_letter.lower()
                )
            else:
                encrypted_text.append(letter)

        return "".join(encrypted_text)

    def decrypt_text(self, text: str, key: int) -> str:
        key = int(key)

        decrypted_text = []
        self.validate_key(key)

        for letter in text:
            if letter.upper() in self.alphabet:
                letter_index = self.alphabet.index(letter.upper())
                output_index = (letter_index - key) % self.alphabet_len
                output_letter = self.alphabet[output_index]

                decrypted_text.append(
                    output_letter if letter.isupper()
                    else output_letter.lower()
                )
            else:
                decrypted_text.append(letter)

        return "".join(decrypted_text)