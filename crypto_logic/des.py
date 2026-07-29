# Permutasi Dasar DES
IP = [58,50,42,34,26,18,10,2, 60,52,44,36,28,20,12,4, 62,54,46,38,30,22,14,6, 64,56,48,40,32,24,16,8,
      57,49,41,33,25,17,9,1, 59,51,43,35,27,19,11,3, 61,53,45,37,29,21,13,5, 63,55,47,39,31,23,15,7]

IP_INV = [40,8,48,16,56,24,64,32, 39,7,47,15,55,23,63,31, 38,6,46,14,54,22,62,30, 37,5,45,13,53,21,61,29,
          36,4,44,12,52,20,60,28, 35,3,43,11,51,19,59,27, 34,2,42,10,50,18,58,26, 33,1,41,9,49,17,57,25]

E = [32,1,2,3,4,5, 4,5,6,7,8,9, 8,9,10,11,12,13, 12,13,14,15,16,17,
     16,17,18,19,20,21, 20,21,22,23,24,25, 24,25,26,27,28,29, 28,29,30,31,32,1]

P = [16,7,20,21,29,12,28,17,1,15,23,26,5,18,31,10,2,8,24,14,32,27,3,9,19,13,30,6,22,11,4,25]

PC1 = [57,49,41,33,25,17,9,1,58,50,42,34,26,18,10,2,59,51,43,35,27,19,11,3,60,52,44,36,63,55,47,39,31,23,15,7,62,54,46,38,30,22,14,6,61,53,45,37,29,21,13,5,28,20,12,4]
PC2 = [14,17,11,24,1,5,3,28,15,6,21,10,23,19,12,4,26,8,16,7,27,20,13,2,41,52,31,37,47,55,30,40,51,45,33,48,44,49,39,56,34,53,46,42,50,36,29,32]

SHIFTS = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]

# S-Box sederhana untuk representasi (Dalam praktiknya DES memakai 8 SBox berbeda).
# Untuk efisiensi, fungsi di bawah hanya mencontohkan permutasi. 
# Pada proyek nyata, Anda perlu menyalin matriks SBOX1 - SBOX8.

def permute(bits, mapping):
    return ''.join(bits[i - 1] for i in mapping)

def left_shift(bits, shifts):
    return bits[shifts:] + bits[:shifts]

def xor(bits1, bits2):
    return ''.join(str(int(a) ^ int(b)) for a, b in zip(bits1, bits2))

def process_des(text, key, mode='encrypt'):
    # Ini adalah representasi alur DES (Disederhanakan untuk menunjukkan tracing)
    pc1_key = permute(key, PC1)
    c, d = pc1_key[:28], pc1_key[28:]
    keys = []
    
    for shift in SHIFTS:
        c = left_shift(c, shift)
        d = left_shift(d, shift)
        keys.append(permute(c + d, PC2))
        
    if mode == 'decrypt':
        keys.reverse()
        
    ip_text = permute(text, IP)
    l, r = ip_text[:32], ip_text[32:]
    
    round_steps = []
    for i in range(16):
        ep = permute(r, E)
        k_xor = xor(ep, keys[i])
        
        # S-BOX Simulation (Memakai dummy substitution untuk contoh kerangka)
        s_out = k_xor[:32] # GANTI dengan lookup S-Box 1-8
        
        p_out = permute(s_out, P)
        new_r = xor(l, p_out)
        l = r
        r = new_r
        round_steps.append(f"Round {i+1}: L={l[:8]}... R={r[:8]}...")
        
    final = permute(r + l, IP_INV) # Note: swap at end
    
    steps = {
        "generate_keys": f"PC-1 menghasilkan {pc1_key[:8]}... \\nMenghasilkan 16 Subkeys...",
        "initial_permutation": f"IP({text[:8]}...) = {ip_text[:16]}...",
        "16_rounds": "\\n".join(round_steps[:3]) + "\\n... (dilanjutkan hingga Round 16)",
        "final_permutation": f"IP-1 = {final}"
    }
    
    return {"final_result": final, "steps": steps}

def encrypt(plaintext, key): return process_des(plaintext, key, 'encrypt')
def decrypt(ciphertext, key): return process_des(ciphertext, key, 'decrypt')