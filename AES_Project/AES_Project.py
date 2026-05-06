import time
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

BLOCK_SIZE = 16

def run_aes_test(size_kb):
    data = os.urandom(size_kb * 1024)
    key = os.urandom(32)
    
    start_time = time.perf_counter()
    cipher = AES.new(key, AES.MODE_CBC)
    iv = cipher.iv
    ciphertext = cipher.encrypt(pad(data, BLOCK_SIZE))
    enc_time = (time.perf_counter() - start_time) * 1000
    
    start_time = time.perf_counter()
    decrypt_cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_data = unpad(decrypt_cipher.decrypt(ciphertext), BLOCK_SIZE)
    dec_time = (time.perf_counter() - start_time) * 1000
    
    return enc_time, dec_time

if __name__ == "__main__":
    print("=== AES Performance Test ===")
    
    test_key = os.urandom(16)
    msg = "Data verification".encode('utf-8')
    c1 = AES.new(test_key, AES.MODE_CBC)
    iv_test = c1.iv
    encrypted = c1.encrypt(pad(msg, BLOCK_SIZE))
    c2 = AES.new(test_key, AES.MODE_CBC, iv_test)
    decrypted = unpad(c2.decrypt(encrypted), BLOCK_SIZE).decode('utf-8')
    print(f"Decryption status: {decrypted}")

    print("\nSpeed Results:")
    for size in [1, 10, 100]:
        e_t, d_t = run_aes_test(size)
        print(f"Size: {size:>3} KB | Enc: {e_t:.4f} ms | Dec: {d_t:.4f} ms")