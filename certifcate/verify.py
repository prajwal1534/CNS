# verify.py
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography import x509

# load key and cert
with open("key.pem","rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)
with open("cert.pem","rb") as f:
    cert = x509.load_pem_x509_certificate(f.read())

message = b"jeevika is awesome"
sig = private_key.sign(
    message,
    padding.PKCS1v15(),
    hashes.SHA256()
)
print("Signature (hex):", (sig.hex()[:25]),"...")

# verify using public key from cert
pub = cert.public_key()
try:
    message = b"jeevika is bad"
    pub.verify(sig, message, padding.PKCS1v15(), hashes.SHA256())
    print("Signature valid")
except Exception as e:
    print("Signature verification failed:", e)
