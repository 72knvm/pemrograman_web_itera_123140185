"use strict";

(() => {
  const nama = "Marvin Karyanda";
  let nilaiLatihan = 85;
  const umurContoh = 20;

  function kategoriUmur(umur) {
    if (umur < 12) return "Anak";
    if (umur < 18) return "Remaja";
    if (umur < 60) return "Dewasa";
    return "Lansia";
  }

  function namaHariInggris(angka) {
    switch (angka) {
      case 1: return "Monday";
      case 2: return "Tuesday";
      case 3: return "Wednesday";
      case 4: return "Thursday";
      case 5: return "Friday";
      case 6: return "Saturday";
      case 7: return "Sunday";
      default: return "Nomor hari tidak valid";
    }
  }

  nilaiLatihan += 2;
  const status = nilaiLatihan >= 70 ? "Lulus" : "Belum lulus";
  const grade = nilaiLatihan >= 80 ? "A" : nilaiLatihan >= 70 ? "B" : "C";
  const daftar = document.querySelector("#kondisional");
  for (const teks of [
    "Nama: " + nama,
    "Nilai " + nilaiLatihan + ": " + status + " (" + grade + ")",
    "Kategori umur " + umurContoh + " tahun: " + kategoriUmur(umurContoh),
    "Hari ke-3: " + namaHariInggris(3),
  ]) {
    const item = document.createElement("li");
    item.textContent = teks;
    daftar.append(item);
  }
})();
