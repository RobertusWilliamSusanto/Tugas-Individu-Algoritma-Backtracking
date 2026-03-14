import time
import os

# ukuran papan dan delay animasi disimpan di variabel global
N = 0
DELAY = 0.3
langkah = 0
jumlah_backtrack = 0

# buat papan kosong berukuran N x N
def buat_papan():
    papan = []
    for i in range(N):
        baris = []
        for j in range(N):
            baris.append(".")
        papan.append(baris)
    return papan

# tampilkan papan ke layar
def tampilkan_papan(papan, pesan):
    global langkah
    langkah += 1

    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 40)
    print("   N-Queens — Algoritma Backtracking")
    print("=" * 40)
    print(f"Langkah ke-{langkah}: {pesan}")
    print()

    for baris in papan:
        print("  ", end="")
        for sel in baris:
            print(f"[{sel}]", end="")
        print()

    print()
    time.sleep(DELAY)

# cek apakah aman meletakkan ratu di posisi (baris, kolom)
def aman(papan, baris, kolom):
    # cek baris yang sama ke kiri
    for k in range(kolom):
        if papan[baris][k] == "Q":
            return False

    # cek diagonal kiri atas
    b = baris - 1
    k = kolom - 1
    while b >= 0 and k >= 0:
        if papan[b][k] == "Q":
            return False
        b -= 1
        k -= 1

    # cek diagonal kiri bawah
    b = baris + 1
    k = kolom - 1
    while b < N and k >= 0:
        if papan[b][k] == "Q":
            return False
        b += 1
        k -= 1

    return True

# fungsi rekursif backtracking
def selesaikan(papan, kolom):
    global jumlah_backtrack

    # base case: semua kolom sudah terisi
    if kolom == N:
        tampilkan_papan(papan, "SOLUSI DITEMUKAN!")
        return True

    # coba setiap baris di kolom ini
    for baris in range(N):
        if aman(papan, baris, kolom):
            papan[baris][kolom] = "Q"
            tampilkan_papan(papan, f"Taruh ratu di baris {baris}, kolom {kolom}")

            # rekursi ke kolom berikutnya
            if selesaikan(papan, kolom + 1):
                return True

            # backtrack: hapus ratu, coba baris lain
            papan[baris][kolom] = "."
            jumlah_backtrack += 1
            tampilkan_papan(papan, f"Backtrack dari baris {baris}, kolom {kolom}")

    return False

# program utama
def main():
    global N, DELAY

    print("=" * 40)
    print("   N-Queens — Algoritma Backtracking")
    print("=" * 40)

    N = int(input("Masukkan nilai N: "))

    pilihan = input("Tampilkan animasi langkah demi langkah? (y/n): ")
    if pilihan == "n":
        DELAY = 0

    papan = buat_papan()

    print(f"\nMencari solusi untuk {N}-Queens...\n")
    time.sleep(0.5)

    mulai = time.time()
    hasil = selesaikan(papan, 0)
    selesai = time.time()

    print("=" * 40)
    if hasil:
        print(f"Solusi ditemukan untuk {N}-Queens!")
    else:
        print(f"Tidak ada solusi untuk {N}-Queens.")

    print(f"Total langkah    : {langkah}")
    print(f"Total backtrack  : {jumlah_backtrack}")
    print(f"Waktu eksekusi   : {round(selesai - mulai, 4)} detik")
    print("=" * 40)

main()