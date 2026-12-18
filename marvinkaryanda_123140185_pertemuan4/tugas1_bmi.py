"""Menghitung BMI dari berat dan tinggi yang dimasukkan pengguna."""

import math


def hitung_bmi(berat, tinggi):
    """Kembalikan BMI dari berat (kg) dan tinggi (m) yang positif."""
    return berat / (tinggi * tinggi)


def kategori_bmi(bmi):
    """Kembalikan kategori berat badan dari angka BMI."""
    if bmi < 18.5:
        return "Berat badan kurang"
    elif bmi < 25:
        return "Berat badan normal"
    elif bmi < 30:
        return "Berat badan berlebih"
    else:
        return "Obesitas"


def baca_angka(pesan):
    """Tampilkan pesan input dan kembalikan angka positif yang valid."""
    while True:
        try:
            angka = float(input(pesan).strip().replace(",", "."))
            if math.isfinite(angka) and angka > 0:
                return angka
        except ValueError:
            pass
        print("Masukkan angka yang lebih besar dari nol.")


def main():
    """Baca berat dan tinggi, lalu cetak hasil BMI. Tidak mengembalikan nilai."""
    print("Penghitung BMI")
    berat = baca_angka("Berat badan (kg): ")
    tinggi = baca_angka("Tinggi badan (m): ")
    bmi = hitung_bmi(berat, tinggi)
    print(f"BMI      : {bmi:.2f}")
    print(f"Kategori : {kategori_bmi(bmi)}")


if __name__ == "__main__":
    main()
