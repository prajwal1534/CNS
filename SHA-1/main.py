import struct

def left_rotate(n, b):
    return ((n << b) | (n >> (32 - b))) & 0xffffffff

def sha1(data: bytes) -> str:
    # Pre-processing
    orig_len_bits = (8 * len(data)) & 0xffffffffffffffff
    # append the bit '1' to the message
    data += b'\x80'
    # append 0 <= k < 512 bits '0', so that the resulting message length (in bits)
    # is congruent to 448 mod 512
    while (len(data) * 8) % 512 != 448:
        data += b'\x00'
    # append original length in 64 bits big-endian
    data += struct.pack('>Q', orig_len_bits)

    # Initialize variables
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    # Process the message in successive 512-bit chunks (64 bytes)
    for i in range(0, len(data), 64):
        chunk = data[i:i+64]
        w = list(struct.unpack('>16I', chunk))
        # Extend to 80 words
        for t in range(16, 80):
            val = left_rotate(w[t-3] ^ w[t-8] ^ w[t-14] ^ w[t-16], 1)
            w.append(val & 0xffffffff)

        a, b, c, d, e = h0, h1, h2, h3, h4

        for t in range(80):
            if 0 <= t <= 19:
                f = (b & c) | ((~b) & d)
                k = 0x5A827999
            elif 20 <= t <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif 40 <= t <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            else:
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (left_rotate(a,5) + f + e + k + w[t]) & 0xffffffff
            e = d
            d = c
            c = left_rotate(b,30)
            b = a
            a = temp

        h0 = (h0 + a) & 0xffffffff
        h1 = (h1 + b) & 0xffffffff
        h2 = (h2 + c) & 0xffffffff
        h3 = (h3 + d) & 0xffffffff
        h4 = (h4 + e) & 0xffffffff

    return '{:08x}{:08x}{:08x}{:08x}{:08x}'.format(h0,h1,h2,h3,h4)

# Quick CLI test & verification with hashlib
if __name__ == "__main__":
    import hashlib
    tests = [b"", b"abc", b"The quick brown fox jumps over the lazy dog"]
    for t in tests:
        my = sha1(t)
        lib = hashlib.sha1(t).hexdigest()
        print(f"Input: {t!r}")
        print("sha1_impl :", my)
        print("hashlib   :", lib)
        print("MATCH?    :", my == lib)
        print("-"*40)

    # Show how small change breaks hash
    a = b"The quick brown fox jumps over the lazy dog"
    bmsg = b"The quick brown fox jumps over the lazy cog"  # one letter changed
    print("Hash A:", sha1(a))
    print("Hash B:", sha1(bmsg))
