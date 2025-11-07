# pure_python_sha1.py
# Pure-Python SHA-1 implementation (compatible with hashlib.sha1)

import hashlib


def _left_rotate(x: int, n: int) -> int:
    """Left rotate a 32-bit integer x by n bits."""
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


def sha1(message: bytes) -> str:
    """Return SHA-1 digest of message as uppercase hex string (40 chars)."""
    # Initialize variables (h0..h4)
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    # Pre-processing: padding
    ml = len(message) * 8  # message length in bits
    padded = message + b'\x80'  # append single '1' bit (0x80)
    # append 0x00 bytes until message length ≡ 448 (mod 512)
    while (len(padded) * 8) % 512 != 448:
        padded += b'\x00'
    # append 64-bit big-endian message length
    padded += ml.to_bytes(8, 'big')

    # Process the message in successive 512-bit chunks (64 bytes)
    for chunk_start in range(0, len(padded), 64):
        chunk = padded[chunk_start:chunk_start + 64]
        # break chunk into sixteen 32-bit big-endian words w[0..15]
        w = [int.from_bytes(chunk[i:i + 4], 'big') for i in range(0, 64, 4)]
        # extend to w[16..79]
        for i in range(16, 80):
            val = w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16]
            w.append(_left_rotate(val, 1))

        # initialize hash value for this chunk
        a, b, c, d, e = h0, h1, h2, h3, h4

        # main loop
        for i in range(80):
            if 0 <= i <= 19:
                f = (b & c) | ((~b) & d)
                k = 0x5A827999
            elif 20 <= i <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif 40 <= i <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            else:
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (_left_rotate(a, 5) + f + e + k + w[i]) & 0xFFFFFFFF
            e = d
            d = c
            c = _left_rotate(b, 30)
            b = a
            a = temp

        # add this chunk's hash to result so far
        h0 = (h0 + a) & 0xFFFFFFFF
        h1 = (h1 + b) & 0xFFFFFFFF
        h2 = (h2 + c) & 0xFFFFFFFF
        h3 = (h3 + d) & 0xFFFFFFFF
        h4 = (h4 + e) & 0xFFFFFFFF

    # Produce the final hash value (big-endian) as hex string
    digest = (h0.to_bytes(4, 'big') + h1.to_bytes(4, 'big') +
              h2.to_bytes(4, 'big') + h3.to_bytes(4, 'big') +
              h4.to_bytes(4, 'big'))
    return digest.hex().upper()


# ---------- Example usage ----------
if __name__ == "__main__":
    s = input("Enter the message to be hashed: ")
    msg_bytes = s.encode('utf-8')  # encode string to bytes (UTF-8)
    hash_hex = sha1(msg_bytes)
    print()
    print("SHA-1 Hash of the message is:", hash_hex)
    print()
    print("First 8 characters of the hash are:", hash_hex[:8])

    # Quick verification using hashlib (optional)
    print("\n(hashlib verification) :", hashlib.sha1(msg_bytes).hexdigest().upper())
