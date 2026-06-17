from cipher.railfence import RailFenceCipher

debugger = RailFenceCipher()
plain = "NGUYEN VAN A"
for k in range(2, 6):
    enc = debugger.rail_fence_encrypt(plain, k)
    dec = debugger.rail_fence_decrypt(enc, k)
    print(f"Key {k}: '{plain}' -> '{enc}' -> '{dec}'")
    if plain != dec:
        print(f"FAILED for key {k}")
