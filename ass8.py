# Caesar Cipher encryption for image data
def encrypt_image(input_path, output_path, shift):
    with open(input_path, "rb") as file:
        image_data = file.read()

    encrypted_data = bytearray()
    for byte in image_data:
        encrypted_data.append((byte + shift) % 256)

    with open(output_path, "wb") as file:
        file.write(encrypted_data)

    print(f"Image encrypted successfully as '{output_path}'.")


# Caesar Cipher decryption for image data
def decrypt_image(input_path, output_path, shift):
    with open(input_path, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = bytearray()
    for byte in encrypted_data:
        decrypted_data.append((byte - shift) % 256)

    with open(output_path, "wb") as file:
        file.write(decrypted_data)

    print(f"Image decrypted successfully as '{output_path}'.")


# MAIN PROGRAM
print("----- Image Encryption and Decryption using Caesar Cipher -----")

# Take input from user
input_image = input("Enter the path to the image file: ")
shift_value = int(input("Enter the shift value (1–255): "))

# Encrypt the image
encrypt_image(input_image, "encrypted_image.png", shift_value)

# Decrypt the image
decrypt_image("encrypted_image.png", "decrypted_image.png", shift_value)
