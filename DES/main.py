from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# --- Function to perform DES encryption ---
def des_encrypt(key, plaintext):
    cipher = DES.new(key, DES.MODE_ECB)  # ECB mode for simplicity
    padded_text = pad(plaintext.encode(), DES.block_size)
    encrypted_text = cipher.encrypt(padded_text)
    return encrypted_text

# --- Function to perform DES decryption ---
def des_decrypt(key, ciphertext):
    cipher = DES.new(key, DES.MODE_ECB)
    decrypted_padded = cipher.decrypt(ciphertext)
    decrypted_text = unpad(decrypted_padded, DES.block_size)
    return decrypted_text.decode()

# --- Main program ---
if __name__ == "__main__":
    key = b'8bytekey'  # DES requires exactly 8 bytes key
    plaintext = input("Enter text to encrypt: ")

    encrypted = des_encrypt(key, plaintext)
    print("\nEncrypted (in hex):", encrypted.hex())

    decrypted = des_decrypt(key, encrypted)
    print("Decrypted text:", decrypted)
