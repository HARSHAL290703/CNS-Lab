import base64

# Each character’s ASCII code (ord(ch)) is increased by 3, then XORed with the key’s ASCII value
def encrypt(text, key):
    encrypted = ""
    key_val = ord(key)
    for ch in text:
        val = (ord(ch) + 3) % 256  # ensure within byte range
        encrypted += chr(val ^ key_val)  # XOR with key
    # Convert to Base64 for visible output
    return base64.b64encode(encrypted.encode()).decode()


def decrypt(encoded, key):
    key_val = ord(key)
    # Decode Base64 back to original encrypted binary
    encrypted = base64.b64decode(encoded.encode()).decode()
    decrypted = ""
    for ch in encrypted:
        val = ord(ch) ^ key_val  # reverse XOR
        decrypted += chr((val - 3) % 256)  # subtract 3 safely
    return decrypted


# Example usage
text = input("Enter the text to encrypt: ")
key = input("Enter a single character key: ")

encrypted_text = encrypt(text, key)
print("\nEncrypted Text (Base64 visible):", encrypted_text)

decrypted_text = decrypt(encrypted_text, key)
print("Decrypted Text:", decrypted_text)
