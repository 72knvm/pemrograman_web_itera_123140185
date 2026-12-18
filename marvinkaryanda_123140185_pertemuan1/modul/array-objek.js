"use strict";

(() => {
  const buku = [
    { judul: "Laut Bercerita", halaman: 379, selesai: true },
    { judul: "Filosofi Teras", halaman: 312, selesai: false },
    { judul: "Aroma Karsa", halaman: 696, selesai: false },
  ];

  const daftar = document.querySelector("#array-objek");
  const ringkasan = [
    "Semua judul: " + buku.map(({ judul }) => judul).join(", "),
    "Masih dibaca: " + buku.filter(({ selesai }) => !selesai).map(({ judul }) => judul).join(", "),
    "Jumlah halaman: " + buku.reduce((total, item) => total + item.halaman, 0),
    "Buku terpanjang: " + [...buku].sort((a, b) => b.halaman - a.halaman)[0].judul,
  ];
  for (const teks of ringkasan) {
    const item = document.createElement("li");
    item.textContent = teks;
    daftar.append(item);
  }
})();
