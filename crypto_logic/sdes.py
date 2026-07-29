# Tabel Permutasi S-DES
P10 = [3, 5, 2, 7, 4, 10, 1, 9, 8, 6]
P8 = [6, 3, 7, 4, 8, 5, 10, 9]
IP = [2, 6, 3, 1, 4, 8, 5, 7]
IP_INV = [4, 1, 3, 5, 7, 2, 8, 6]
EP = [4, 1, 2, 3, 2, 3, 4, 1]
P4 = [2, 4, 3, 1]

S0 = [
    [1, 0, 3, 2],
    [3, 2, 1, 0],
    [0, 2, 1, 3],
    [3, 1, 3, 2]
]

S1 = [
    [0, 1, 2, 3],
    [2, 0, 1, 3],
    [3, 0, 1, 0],
    [2, 1, 0, 3]
]

def permute(bits, mapping):
    return ''.join(bits[i - 1] for i in mapping)

def left_shift(bits, shifts):
    return bits[shifts:] + bits[:shifts]

def xor(bits1, bits2):
    return ''.join(str(int(a) ^ int(b)) for a, b in zip(bits1, bits2))

def sbox_lookup(sbox, bits):
    row = int(bits[0] + bits[3], 2)
    col = int(bits[1] + bits[2], 2)
    val = sbox[row][col]
    return f"{val:02b}"

def generate_keys(key):
    p10_key = permute(key, P10)
    left, right = p10_key[:5], p10_key[5:]
    
    # LS-1
    ls1_left, ls1_right = left_shift(left, 1), left_shift(right, 1)
    k1 = permute(ls1_left + ls1_right, P8)
    
    # LS-2
    ls2_left, ls2_right = left_shift(ls1_left, 2), left_shift(ls1_right, 2)
    k2 = permute(ls2_left + ls2_right, P8)
    
    return k1, k2, p10_key, ls1_left, ls1_right, ls2_left, ls2_right

def f_k(bits, key):
    left, right = bits[:4], bits[4:]
    ep = permute(right, EP)
    xored = xor(ep, key)
    
    s0_out = sbox_lookup(S0, xored[:4])
    s1_out = sbox_lookup(S1, xored[4:])
    
    p4_out = permute(s0_out + s1_out, P4)
    new_left = xor(left, p4_out)
    
    return new_left + right, ep, xored, s0_out, s1_out, p4_out

def process_sdes(text, key, mode='encrypt'):
    k1, k2, p10_key, l1, r1, l2, r2 = generate_keys(key)
    
    if mode == 'decrypt':
        k1, k2 = k2, k1
        
    ip_text = permute(text, IP)
    
    # Round 1
    fk1_out, ep1, xor1, s0_1, s1_1, p4_1 = f_k(ip_text, k1)
    
    # Swap
    swapped = fk1_out[4:] + fk1_out[:4]
    
    # Round 2
    fk2_out, ep2, xor2, s0_2, s1_2, p4_2 = f_k(swapped, k2)
    
    # Final Permutation
    final = permute(fk2_out, IP_INV)
    
    steps = {
        "generate_keys": f"P10: {p10_key}\\nLS-1 L: {l1}, R: {r1} -> K1: {k1}\\nLS-2 L: {l2}, R: {r2} -> K2: {k2}",
        "initial_permutation": f"IP({text}) = {ip_text}",
        "round_1": f"E/P: {ep1}\\nXOR Key: {xor1}\\nS-Box: S0={s0_1}, S1={s1_1}\\nP4: {p4_1}\\nOutput L (XOR): {fk1_out[:4]}\\nSwap (SW): {swapped}",
        "round_2": f"E/P: {ep2}\\nXOR Key: {xor2}\\nS-Box: S0={s0_2}, S1={s1_2}\\nP4: {p4_2}\\nOutput L (XOR): {fk2_out[:4]}",
        "final_permutation": f"IP-1({fk2_out}) = {final}"
    }
    
    return {"final_result": final, "steps": steps}

def encrypt(plaintext, key): return process_sdes(plaintext, key, 'encrypt')
def decrypt(ciphertext, key): return process_sdes(ciphertext, key, 'decrypt')