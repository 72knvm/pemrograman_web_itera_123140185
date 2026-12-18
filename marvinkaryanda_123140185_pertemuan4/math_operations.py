"""Rumus geometri dan konversi suhu yang dapat dipakai ulang."""

from math import pi

PI = pi


def luas_persegi(sisi):
    """Kembalikan luas persegi dari panjang sisi."""
    return sisi ** 2


def keliling_persegi(sisi):
    """Kembalikan keliling persegi dari panjang sisi."""
    return 4 * sisi


def luas_persegi_panjang(panjang, lebar):
    """Kembalikan luas dari panjang dan lebar persegi panjang."""
    return panjang * lebar


def keliling_persegi_panjang(panjang, lebar):
    """Kembalikan keliling dari panjang dan lebar persegi panjang."""
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari):
    """Kembalikan luas lingkaran dari jari-jari."""
    return PI * jari_jari ** 2


def keliling_lingkaran(jari_jari):
    """Kembalikan keliling lingkaran dari jari-jari."""
    return 2 * PI * jari_jari


def celsius_ke_fahrenheit(celsius):
    """Kembalikan suhu dalam Fahrenheit dari nilai Celsius."""
    return celsius * 9 / 5 + 32


def celsius_ke_kelvin(celsius):
    """Kembalikan suhu dalam Kelvin dari nilai Celsius."""
    return celsius + 273.15
