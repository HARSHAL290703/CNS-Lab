import socket
import random
import time
import math
import threading

# ===================== RSA IMPLEMENTATION =====================

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_prime(min_value=100, max_value=500):
    while True:
        p = random.randint(min_value, max_value)
        if is_prime(p):
            return p

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def mod_inverse(e, phi):
    gcd_val, x, _ = extended_gcd(e, phi)
    if gcd_val != 1:
        raise ValueError("Inverse doesn't exist")
    return x % phi

def find_coprime(phi):
    while True:
        e = random.randint(2, phi - 1)
        if gcd(e, phi) == 1:
            return e

class RSAKeyPair:
    def __init__(self):
        self.p = generate_prime()
        self.q = generate_prime()
        self.n = self.p * self.q
        self.phi = (self.p - 1) * (self.q - 1)
        self.e = find_coprime(self.phi)
        self.d = mod_inverse(self.e, self.phi)

    def encrypt(self, message: str):
        # Convert each character to number, encrypt, return list
        return [pow(ord(ch), self.e, self.n) for ch in message]

    def decrypt(self, cipher_list):
        return ''.join([chr(pow(c, self.d, self.n)) for c in cipher_list])

# ===================== RECEIVER (Server) =====================

def receiver():
    rsa = RSAKeyPair()
    print(f"Receiver: Public Key (e={rsa.e}, n={rsa.n})")
    print(f"Receiver: Private Key (d={rsa.d}, n={rsa.n})")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.bind(('localhost', 65432))
        server_sock.listen()
        print("Receiver: Waiting for Sender to connect...")
        conn, addr = server_sock.accept()

        with conn:
            print(f"Receiver: Connected by {addr}")

            # Send public key
            public_key = f"{rsa.e},{rsa.n}"
            conn.sendall(public_key.encode())
            print("Receiver: Sent Public Key to Sender.")

            # Receive ciphertext
            data = conn.recv(8192).decode()
            cipher_list = list(map(int, data.split(',')))
            print(f"Receiver: Ciphertext received → {cipher_list}")

            start_dec = time.perf_counter()
            plaintext = rsa.decrypt(cipher_list)
            dec_time = time.perf_counter() - start_dec

            print(f"Receiver: Decrypted message → '{plaintext}'")
            print(f"Receiver: Decryption Time → {dec_time:.6f} seconds")

    print("Receiver: Socket closed.\n")

# ===================== SENDER (Client) =====================

def sender():
    time.sleep(1)  # Give receiver time to start

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_sock:
        client_sock.connect(('localhost', 65432))
        print("Sender: Connected to Receiver, waiting for Public Key...")

        # Receive public key
        data = client_sock.recv(4096).decode()
        e, n = map(int, data.split(','))
        print(f"Sender: Received Public Key (e={e}, n={n})")

        # Input message to send
        message = "HELLO RSA"
        print(f"Sender: Plaintext → '{message}'")

        start_enc = time.perf_counter()
        cipher_list = [pow(ord(ch), e, n) for ch in message]
        enc_time = time.perf_counter() - start_enc

        print(f"Sender: Ciphertext → {cipher_list}")
        print(f"Sender: Encryption Time → {enc_time:.6f} seconds")

        # Send ciphertext
        client_sock.sendall(','.join(map(str, cipher_list)).encode())
        print("Sender: Sent Ciphertext to Receiver.")

    print("Sender: Socket closed.\n")

# ===================== MAIN THREAD =====================

if __name__ == "__main__":
    t1 = threading.Thread(target=receiver, name="ReceiverThread")
    t2 = threading.Thread(target=sender, name="SenderThread")

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    print("Done.")
