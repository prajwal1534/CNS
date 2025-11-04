    # hill_cipher.py
from typing import List
import math

ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def matrix_mul(A: List[List[int]], B: List[List[int]], mod: int):
    n = len(A)
    m = len(B[0])
    p = len(B)
    C = [[0]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            s = 0
            for k in range(p):
                s += A[i][k] * B[k][j]
            C[i][j] = s % mod
    return C

def text_to_vector(text, n):
    nums = [ord(ch) - 65 for ch in text]
    # chunk into size n
    chunks = []
    for i in range(0, len(nums), n):
        chunk = nums[i:i+n]
        if len(chunk) < n:
            chunk += [ord('X') - 65] * (n - len(chunk))
        chunks.append([[x] for x in chunk])
    return chunks

def vector_to_text(vecs):
    s = ""
    for v in vecs:
        for row in v:
            s += ALPH[row[0] % 26]
    return s

def encrypt(plaintext: str, key: List[List[int]]):
    plaintext = "".join([c for c in plaintext.upper() if c.isalpha()])
    n = len(key)
    chunks = text_to_vector(plaintext, n)
    cipher_chunks = [matrix_mul(key, ch, 26) for ch in chunks]
    return vector_to_text(cipher_chunks)

def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1

def modinv(a, m):
    g, x, _ = egcd(a % m, m)
    if g != 1:
        return None
    return x % m

def matrix_det(mat, mod):
    # compute determinant for small n (use recursion)
    n = len(mat)
    if n == 1:
        return mat[0][0] % mod
    det = 0
    for c in range(n):
        sub = [[mat[r][k] for k in range(n) if k != c] for r in range(1, n)]
        sign = -1 if (c % 2) else 1
        det += sign * mat[0][c] * matrix_det(sub, mod)
    return det % mod

def matrix_adjugate(mat, mod):
    n = len(mat)
    # compute cofactor matrix then transpose
    cof = [[0]*n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            # minor
            sub = [[mat[i][j] for j in range(n) if j != c] for i in range(n) if i != r]
            sign = -1 if ((r + c) % 2) else 1
            cof[r][c] = (sign * matrix_det(sub, mod)) % mod
    # transpose cof to get adjugate
    adj = [[cof[j][i] % mod for j in range(n)] for i in range(n)]
    return adj

def invert_matrix_mod(mat, mod):
    det = matrix_det(mat, mod)
    inv_det = modinv(det, mod)
    if inv_det is None:
        return None
    adj = matrix_adjugate(mat, mod)
    n = len(mat)
    inv = [[(inv_det * adj[i][j]) % mod for j in range(n)] for i in range(n)]
    return inv


def decrypt(ciphertext: str, key: List[List[int]]):
    ciphertext = "".join([c for c in ciphertext.upper() if c.isalpha()])
    n = len(key)
    inv_key = invert_matrix_mod(key, 26)
    if inv_key is None:
        raise ValueError("Key matrix is not invertible modulo 26; cannot decrypt.")
    chunks = text_to_vector(ciphertext, n)
    plain_chunks = [matrix_mul(inv_key, ch, 26) for ch in chunks]
    return vector_to_text(plain_chunks)

# Example usage & CLI
if __name__ == "__main__":
    # Example 2x2 key (must be invertible mod 26). This key has det = 5 -> invertible.
    key2 = [[3, 3],
            [2, 5]]
    print("Example key:", key2)
    pt = "HELLOWORLD"
    ct = encrypt(pt, key2)
    print("Plain:", pt)
    print("Cipher:", ct)
    pt2 = decrypt(ct, key2)
    print("Decrypted:", pt2)

    # Failure demo: non-invertible key (det shares factor with 26)
    '''bad_key = [[2, 4],
               [2, 4]]  # determinant 0
    try:
        _ = invert_matrix_mod(bad_key, 26)
        print("Bad key unexpectedly invertible")
    except Exception as e:
        print("Bad key inversion error (expected):", e)'''