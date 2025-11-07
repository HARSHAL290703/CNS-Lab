# 1. Caesar Cipher (shift by fixed number)
def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 'A' if ch.isupper() else 'a'
            result += chr((ord(ch) - ord(base) + shift) % 26 + ord(base))
        else:
            result += ch
    return result

# 2. Monoalphabetic Cipher (using key-value pairs)
def monoalphabetic_encrypt(text, key_map):
    result = ""
    for ch in text.upper():
        if ch.isalpha():
            result += key_map[ord(ch) - 65]
        else:
            result += ch
    return result

# 3. Polyalphabetic (instead of single shift, each letter decides how much to shift)
def vigenere_encrypt(plaintext, key):
    cipher = ""
    key = key.upper()
    for i, ch in enumerate(plaintext.upper()):
        if ch.isalpha():
            shift = ord(key[i % len(key)]) - 65
            cipher += chr((ord(ch) - 65 + shift) % 26 + 65)
        else:
            cipher += ch
    return cipher

# 4. Rail Fence Cipher (define number of rail tracks, and wrote in zig zag pattern)
def rail_fence_encrypt(text, key):
    rail = ['' for _ in range(key)]
    direction, row = 1, 0
    for ch in text:
        rail[row] += ch
        row += direction
        if row == 0 or row == key - 1:
            direction *= -1
    return ''.join(rail)

# 5. Vernam Cipher  (key is xored with text)
def vernam_encrypt(plaintext, key):
    cipher = ''
    for p, k in zip(plaintext.upper(), key.upper()):
        cipher += chr(((ord(p) - 65) ^ (ord(k) - 65)) + 65)
    return cipher


# ---- TESTING ----
plain = "HARSHAL"
print("Caesar Cipher:", caesar_encrypt(plain, 3))

key_map = list("QWERTYUIOPASDFGHJKLZXCVBNM")
print("Monoalphabetic:", monoalphabetic_encrypt(plain, key_map))

print("Vigenere Cipher:", vigenere_encrypt(plain, "KEY"))

print("Rail Fence Cipher:", rail_fence_encrypt("HELLO WORLD", 2))

print("Vernam Cipher:", vernam_encrypt("HELLO", "XMCKL"))

