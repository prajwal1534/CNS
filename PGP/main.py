from pgpy import PGPKey, PGPUID, PGPMessage
from pgpy.constants import PubKeyAlgorithm, KeyFlags, HashAlgorithm, SymmetricKeyAlgorithm, CompressionAlgorithm

def generate_key(name, email, password):
    key = PGPKey.new(PubKeyAlgorithm.RSAEncryptOrSign, 2048)
    uid = PGPUID.new(name, email=email)
    key.add_uid(uid,
                usage={KeyFlags.Sign, KeyFlags.EncryptCommunications},
                hashes=[HashAlgorithm.SHA256],
                ciphers=[SymmetricKeyAlgorithm.AES256],
                compression=[CompressionAlgorithm.ZLIB])
    key.protect(password, SymmetricKeyAlgorithm.AES256, HashAlgorithm.SHA256)
    return key

def sign_and_encrypt(plaintext, sender_priv, sender_pass, receiver_pub):
    # Sign plaintext in detached mode
    with sender_priv.unlock(sender_pass):
        signature = sender_priv.sign(plaintext, detached=True)
    
    # Encrypt plaintext string
    msg = PGPMessage.new(plaintext)
    encrypted_msg = receiver_pub.encrypt(msg)
    
    return encrypted_msg, signature

def decrypt_and_verify(encrypted_msg, receiver_priv, receiver_pass, signature, sender_pub):
    # Decrypt message
    with receiver_priv.unlock(receiver_pass):
        decrypted_msg = receiver_priv.decrypt(encrypted_msg)
    
    # Verify detached signature against decrypted text
    verified = sender_pub.verify(decrypted_msg.message, signature)
    
    return decrypted_msg.message, verified

def demo():
    print("=== PGP Demo ===\n")

    alice_pass = "alicepass"
    bob_pass = "bobpass"

    print("[*] Generating keys...")
    alice_priv = generate_key("Alice", "alice@example.com", alice_pass)
    bob_priv = generate_key("Bob", "bob@example.com", bob_pass)
    alice_pub = alice_priv.pubkey
    bob_pub = bob_priv.pubkey
    print("[+] Keys generated.\n")

    plaintext = "Hello Bob! This is a simple PGP-style message. Confidential and signed by Alice."
    print("Plaintext:\n", plaintext, "\n")

    encrypted_msg, signature = sign_and_encrypt(plaintext, alice_priv, alice_pass, bob_pub)
    print("Encrypted message:\n", encrypted_msg, "\n")
    print("Signature (detached):\n", signature, "\n")

    decrypted_text, verified = decrypt_and_verify(encrypted_msg, bob_priv, bob_pass, signature, alice_pub)
    print("Decrypted message:\n", decrypted_text)
    print("Signature verified:", verified)

if __name__ == "__main__":
    demo()
