"use strict";

(() => {
  function faktorial(angka) {
    let hasil = 1;
    for (let i = 2; i <= angka; i++) hasil *= i;
    return hasil;
  }

  function bilanganPrima(angka) {
    if (angka < 2) return false;
    for (let i = 2; i * i <= angka; i++) {
      if (angka % i === 0) return false;
    }
    return true;
  }

  const kaliTujuh = [];
  for (let i = 1; i <= 10; i++) kaliTujuh.push(7 * i);
  const fizzBuzz = [];
  for (let angka = 1; angka <= 100; angka++) {
    let teks = "";
    if (angka % 3 === 0) teks += "Fizz";
    if (angka % 4 === 0) teks += "Buzz";
    fizzBuzz.push(teks || angka);
  }

  const daftar = document.querySelector("#perulangan");
  for (const teks of [
    "Perkalian 7: " + kaliTujuh.join(", "),
    "5! = " + faktorial(5),
    "17 bilangan prima: " + (bilanganPrima(17) ? "Ya" : "Tidak"),
    "FizzBuzz (kelipatan 3 dan 4): " + fizzBuzz.join(", "),
  ]) {
    const item = document.createElement("li");
    item.textContent = teks;
    daftar.append(item);
  }

  document.querySelector("#bmi-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const berat = document.querySelector("#berat").valueAsNumber;
    const tinggi = document.querySelector("#tinggi").valueAsNumber;
    document.querySelector("#bmi").textContent = "BMI: " + (berat / tinggi ** 2).toFixed(2);
  });
})();
