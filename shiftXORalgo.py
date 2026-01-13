def encrypt(text, key, shift=2):
    k = len(key)
    result = ""
    for ch in text:
        val = ord(ch)
        val = val + shift
        val = val ^ k
        result += chr(val)
    return result

def decrypt(cipher, key, shift=2):
    k = len(key)
    result = ""
    for ch in cipher:
        val = ord(ch)
        val = val ^ k
        val = val - shift
        result += chr(val)
    return result

# Example
key = "abc"
ciphertext = encrypt("hello channel welcome to my guys", key)
plaintext = decrypt(ciphertext, key)

print("Cipher:", ciphertext)
print("Plain:", plaintext)
