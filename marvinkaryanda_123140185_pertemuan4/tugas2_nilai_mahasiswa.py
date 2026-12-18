"""Mengolah nilai dari lima data mahasiswa contoh."""

DATA_MAHASISWA = [
    {"nama": "Nadia Putri", "nim": "123140201", "nilai_uts": 86,
     "nilai_uas": 92, "nilai_tugas": 90},
    {"nama": "Raka Pratama", "nim": "123140202", "nilai_uts": 72,
     "nilai_uas": 76, "nilai_tugas": 80},
    {"nama": "Dina Safitri", "nim": "123140203", "nilai_uts": 62,
     "nilai_uas": 68, "nilai_tugas": 72},
    {"nama": "Farhan Akbar", "nim": "123140204", "nilai_uts": 48,
     "nilai_uas": 58, "nilai_tugas": 66},
    {"nama": "Salsa Kirana", "nim": "123140205", "nilai_uts": 41,
     "nilai_uas": 48, "nilai_tugas": 50},
]


def hitung_nilai_akhir(mahasiswa):
    """Kembalikan nilai akhir dari dictionary berisi UTS, UAS, dan tugas."""
    # Kalikan bobot sebagai bilangan bulat sebelum dibagi agar grade tepat.
    return (
        3 * mahasiswa["nilai_uts"]
        + 4 * mahasiswa["nilai_uas"]
        + 3 * mahasiswa["nilai_tugas"]
    ) / 10


def tentukan_grade(nilai):
    """Kembalikan huruf grade A hingga E dari nilai akhir."""
    if nilai >= 80:
        return "A"
    if nilai >= 70:
        return "B"
    if nilai >= 60:
        return "C"
    if nilai >= 50:
        return "D"
    return "E"


def main():
    """Olah dan cetak tabel serta nilai ekstrem. Tidak mengembalikan nilai."""
    hasil = []
    for mahasiswa in DATA_MAHASISWA:
        nilai = hitung_nilai_akhir(mahasiswa)
        hasil.append({
            "nama": mahasiswa["nama"],
            "nim": mahasiswa["nim"],
            "nilai_akhir": nilai,
            "grade": tentukan_grade(nilai),
        })

    print("Rekap Nilai Mahasiswa")
    print(f"{'Nama':<20} {'NIM':<12} {'Nilai Akhir':>12} {'Grade':>6}")
    print("-" * 53)
    for baris in hasil:
        print(
            f"{baris['nama']:<20} {baris['nim']:<12} "
            f"{baris['nilai_akhir']:>12.2f} {baris['grade']:>6}"
        )

    nilai_akhir = [baris["nilai_akhir"] for baris in hasil]
    for label, nilai in (
        ("Tertinggi", max(nilai_akhir)),
        ("Terendah", min(nilai_akhir)),
    ):
        for baris in hasil:
            if baris["nilai_akhir"] == nilai:
                print(f"{label}: {baris['nama']} ({baris['nim']}) — {nilai:.2f}")


if __name__ == "__main__":
    main()
