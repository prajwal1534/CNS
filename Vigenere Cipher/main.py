# vigenere.py
import string

ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def preprocess(text):
    return "".join([c for c in text.upper() if c.isalpha()])

def encrypt(plaintext, key):
    pt = preprocess(plaintext)
    k = preprocess(key)
    if not k:
        raise ValueError("Key must contain letters")
    cipher = []
    for i, ch in enumerate(pt):
        pval = ord(ch) - 65
        kval = ord(k[i % len(k)]) - 65
        cipher.append(chr((pval + kval) % 26 + 65))
    return "".join(cipher)

def decrypt(ciphertext, key):
    ct = preprocess(ciphertext)
    k = preprocess(key)
    if not k:
        raise ValueError("Key must contain letters")
    plain = []
    for i, ch in enumerate(ct):
        cval = ord(ch) - 65
        kval = ord(k[i % len(k)]) - 65
        plain.append(chr((cval - kval) % 26 + 65))
    return "".join(plain)

if __name__ == "__main__":
    pt = "PANICATTACK"
    key = "LEMON"
    ct = encrypt(pt, key)
    print("Plain:", pt)
    print("Key:", key)
    print("Cipher:", ct)
    print("Decrypted:", decrypt(ct, key))

    # Failure demo: wrong key
    wrong = "WRONG"
    print("Decrypt with wrong key gives:", decrypt(ct, wrong))
