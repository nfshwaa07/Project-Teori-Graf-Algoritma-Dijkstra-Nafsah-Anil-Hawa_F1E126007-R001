import heapq

# DATA BANDARA
bandara = {
    "CGK": "Soekarno-Hatta (Jakarta)",
    "KNO": "Kualanamu (Medan)",
    "YIA": "Yogyakarta International Airport",
    "SUB": "Juanda (Surabaya)",
    "DPS": "Ngurah Rai (Bali)"
}

# GRAF BERBOBOT: JARAK ANTARBANDARA (KM)
# Data jarak berikut merupakan ilustrasi untuk proyek.
graf = {
    "CGK": {"KNO": 1390, "YIA": 430},
    "KNO": {"CGK": 1390, "SUB": 2190, "DPS": 2270},
    "YIA": {"CGK": 430, "SUB": 290},
    "SUB": {"KNO": 2190, "YIA": 290, "DPS": 305},
    "DPS": {"SUB": 305, "KNO": 2270}
}


def tampilkan_bandara():
    print("\n=== DAFTAR BANDARA ===")
    for kode, nama in bandara.items():
        print(f"{kode} - {nama}")


def tampilkan_jalur():
    print("\n=== JALUR PENERBANGAN ===")
    urutan = list(bandara)
    for asal in graf:
        for tujuan, jarak in graf[asal].items():
            # Menampilkan setiap jalur satu kali saja.
            if urutan.index(asal) < urutan.index(tujuan):
                print(f"{asal} -> {tujuan}: {jarak} km")


def dijkstra(asal, tujuan):
    # Menyimpan jarak minimum sementara dari bandara asal.
    jarak = {kode: float("inf") for kode in graf}
    sebelumnya = {}

    jarak[asal] = 0
    antrian = [(0, asal)]

    while antrian:
        jarak_sekarang, posisi = heapq.heappop(antrian)

        # Lewati data antrian yang sudah tidak terbaru.
        if jarak_sekarang > jarak[posisi]:
            continue

        if posisi == tujuan:
            break

        for tetangga, bobot in graf[posisi].items():
            jarak_baru = jarak_sekarang + bobot

            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                sebelumnya[tetangga] = posisi
                heapq.heappush(antrian, (jarak_baru, tetangga))

    if jarak[tujuan] == float("inf"):
        return None, None

    # Menyusun kembali jalur dari tujuan ke asal.
    rute = []
    posisi = tujuan

    while posisi != asal:
        rute.append(posisi)
        posisi = sebelumnya[posisi]

    rute.append(asal)
    rute.reverse()

    return rute, jarak[tujuan]


def cari_rute():
    tampilkan_bandara()

    asal = input("\nMasukkan kode bandara asal: ").upper().strip()
    tujuan = input("Masukkan kode bandara tujuan: ").upper().strip()

    if asal not in bandara or tujuan not in bandara:
        print("Kode bandara tidak ditemukan!")
        return

    if asal == tujuan:
        print("Bandara asal dan tujuan tidak boleh sama!")
        return

    rute, total = dijkstra(asal, tujuan)

    if rute is None:
        print("Rute penerbangan tidak ditemukan!")
    else:
        print("\n=== HASIL PENCARIAN RUTE ===")
        for kode in rute:
            print(f"{kode} - {bandara[kode]}")

        print("\nRute terbaik:", " -> ".join(rute))
        print("Total jarak:", total, "km")


def menu():
    while True:
        print("\n===== SKYROUTE =====")
        print("1. Daftar Bandara")
        print("2. Daftar Jalur Penerbangan")
        print("3. Cari Rute Terpendek")
        print("4. Keluar")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_bandara()
        elif pilihan == "2":
            tampilkan_jalur()
        elif pilihan == "3":
            cari_rute()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan SkyRoute!")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 1-4.")


if __name__ == "__main__":
    menu()
