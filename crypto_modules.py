# crypto_modules.py
import hashlib

def caesar_decrypt(ciphertext, shift):
    """Giải mã Caesar dịch vòng"""
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            plaintext += chr((ord(char) - start - shift) % 26 + start)
        else:
            plaintext += char
    return plaintext

# Bảng tra cứu phục vụ riêng cho thử thách bẻ hash ở màn 5
RAINBOW_TABLE = {
    hashlib.sha256(b"password").hexdigest(): "password"
}