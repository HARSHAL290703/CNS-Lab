#using public pvt keys encrypting and decreatping message and usinbg digital signature

import random
import hashlib

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


# Function to find GCD
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


# Function to find modular inverse
def mod_inverse(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None


# Function to generate RSA key pair
def generate_keypair():
    p = q = 1

    while not is_prime(p):
        p = random.randint(100, 1000)
    while not is_prime(q) or p == q:
        q = random.randint(100, 1000)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = random.randint(2, phi - 1)
    while gcd(e, phi) != 1:
        e = random.randint(2, phi - 1)

    d = mod_inverse(e, phi)
    return ((e, n), (d, n))


# RSA Encryption
def rsa_encrypt(message, key):
    e, n = key
    return [pow(ord(char), e, n) for char in message]


# RSA Decryption
def rsa_decrypt(cipher, key):
    d, n = key
    return ''.join([chr(pow(char, d, n)) for char in cipher])


# Generate digital signature using SHA-256 hash
def generate_signature(message, private_key):
    hashed = hashlib.sha256(message.encode()).hexdigest()
    return rsa_encrypt(hashed, private_key)


# Verify digital signature
def verify_signature(message, signature, public_key):
    hashed = hashlib.sha256(message.encode()).hexdigest()
    decrypted_hash = rsa_decrypt(signature, public_key)
    return hashed == decrypted_hash


# MAIN PROGRAM
print("Generating RSA Key Pair...")
public_key, private_key = generate_keypair()

print("Public Key (e, n):", public_key)
print("Private Key (d, n):", private_key)

message = input("\nEnter the message to be sent: ")

# Encrypt and sign
encrypted_message = rsa_encrypt(message, public_key)
signature = generate_signature(message, private_key)

print("\nEncrypted Message:", encrypted_message)
print("Digital Signature:", signature)

# Receiver side: decrypt and verify
received_message = rsa_decrypt(encrypted_message, private_key)
is_valid = verify_signature(received_message, signature, public_key)

print("\nDecrypted Message:", received_message)
if is_valid:
    print("Signature is valid. Message integrity verified.")
else:
    print("Invalid Signature. Message may have been tampered with.")
