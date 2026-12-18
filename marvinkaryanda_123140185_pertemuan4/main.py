"""Menjalankan contoh perhitungan dari modul math_operations."""

import math_operations
from math_operations import celsius_ke_fahrenheit, celsius_ke_kelvin


def main():
    """Panggil semua fungsi modul dan cetak hasil. Tidak mengembalikan nilai."""
    print("Geometri")
    sisi = 6
    print(f"Persegi (sisi {sisi} cm)")
    print(f"  Luas: {math_operations.luas_persegi(sisi):.2f} cm²")
    print(f"  Keliling: {math_operations.keliling_persegi(sisi):.2f} cm")

    panjang, lebar = 8, 3
    luas = math_operations.luas_persegi_panjang(panjang, lebar)
    keliling = math_operations.keliling_persegi_panjang(panjang, lebar)
    print(f"Persegi panjang ({panjang} x {lebar} cm)")
    print(f"  Luas: {luas:.2f} cm²")
    print(f"  Keliling: {keliling:.2f} cm")

    jari_jari = 4.5
    print(f"Lingkaran (jari-jari {jari_jari} cm)")
    print(f"  Luas: {math_operations.luas_lingkaran(jari_jari):.2f} cm²")
    print(f"  Keliling: {math_operations.keliling_lingkaran(jari_jari):.2f} cm")
    print()
    print("Konversi Suhu")
    for suhu in (0, 27, 100):
        fahrenheit = celsius_ke_fahrenheit(suhu)
        kelvin = celsius_ke_kelvin(suhu)
        print(f"{suhu:>3} °C = {fahrenheit:>6.2f} °F = {kelvin:>6.2f} K")


if __name__ == "__main__":
    main()
