# ====== Algoritma Substitusi + Transposisi ======

def substitusi(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            shift = key % 26
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def transposisi(text, key):
    ciphertext = [''] * key
    for col in range(key):
        pointer = col
        while pointer < len(text):
            ciphertext[col] += text[pointer]
            pointer += key
    return ''.join(ciphertext)

def gabung_enkripsi(text, key1, key2):
    step1 = substitusi(text, key1)
    step2 = transposisi(step1, key2)
    return step2

def gabung_dekripsi(cipher, key1, key2):
    # Dekripsi transposisi
    n = len(cipher)
    kolom = n // key2
    baris_tambahan = n % key2
    plaintext = [''] * key2
    index = 0
    for col in range(key2):
        panjang = kolom + (1 if col < baris_tambahan else 0)
        plaintext[col] = cipher[index:index+panjang]
        index += panjang

    hasil_transposisi = ''
    for i in range(kolom + 1):
        for col in range(key2):
            if i < len(plaintext[col]):
                hasil_transposisi += plaintext[col][i]

    # Dekripsi substitusi
    result = ""
    for char in hasil_transposisi:
        if char.isalpha():
            shift = -key1 % 26
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

# ====== Program Utama ======
plain = input("Masukkan teks yang ingin dienkripsi: ")
key_sub = int(input("Masukkan key substitusi (angka): "))
key_trans = int(input("Masukkan key transposisi (angka): "))

cipher = gabung_enkripsi(plain, key_sub, key_trans)
print("\nHasil Enkripsi (Ciphertext):", cipher)

hasil = gabung_dekripsi(cipher, key_sub, key_trans)
print("Hasil Dekripsi (Kembali ke plaintext):", hasil)
