"use strict";

const STORAGE_KEY = "paw-mini-pos.cart";
const currency = new Intl.NumberFormat("id-ID", {
  style: "currency",
  currency: "IDR",
  minimumFractionDigits: 0,
  maximumFractionDigits: 2,
});

const form = document.querySelector("#item-form");
const cartBody = document.querySelector("#cart-body");
const bayarInput = document.querySelector("#bayar");
const resetButton = document.querySelector("#reset");
const statusBayar = document.querySelector("#status-bayar");
const storageWarning = document.querySelector("#storage-warning");
const fields = {
  nama: document.querySelector("#nama"),
  harga: document.querySelector("#harga"),
  qty: document.querySelector("#qty"),
};

let cart = loadCart();
let totalAkhir = 0;

function validateItem({ nama, harga, qty }) {
  const errors = {};
  if (typeof nama !== "string" || nama.trim().length < 3) {
    errors.nama = "Nama barang minimal 3 karakter.";
  }
  if (!Number.isFinite(harga) || harga < 500) {
    errors.harga = "Masukkan harga minimal Rp500.";
  }
  if (!Number.isSafeInteger(qty) || qty < 1) {
    errors.qty = "Jumlah harus berupa bilangan bulat minimal 1.";
  }
  return errors;
}

function showStorageWarning(message) {
  storageWarning.hidden = !message;
  storageWarning.textContent = message;
}

function loadCart() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) ?? "[]");
    if (!Array.isArray(saved)) throw new TypeError("Isi keranjang bukan array.");
    return saved.filter((item) => item && !Object.keys(validateItem(item)).length);
  } catch {
    showStorageWarning("Keranjang tersimpan tidak bisa dibaca. Kamu bisa memulai transaksi baru.");
    return [];
  }
}

function saveCart() {
  try {
    if (cart.length) localStorage.setItem(STORAGE_KEY, JSON.stringify(cart));
    else localStorage.removeItem(STORAGE_KEY);
    showStorageWarning("");
  } catch {
    showStorageWarning("Perubahan hanya tersimpan sampai halaman ditutup atau dimuat ulang.");
  }
}

function setError(name, message = "") {
  const element = document.querySelector("#" + name + "-error");
  element.textContent = message;
  element.hidden = !message;
  fields[name].setAttribute("aria-invalid", Boolean(message));
}

function subtotal({ harga, qty }) {
  return Math.round(harga * qty * 100) / 100;
}

function updatePayment() {
  const uangBayar = bayarInput.valueAsNumber;
  const change = document.querySelector("#kembalian");
  statusBayar.hidden = true;
  bayarInput.setAttribute("aria-invalid", "false");
  change.value = "—";

  if (!cart.length || (!bayarInput.value && !bayarInput.validity.badInput)) return;
  if (!Number.isFinite(uangBayar) || uangBayar < 0) {
    statusBayar.textContent = "Masukkan uang bayar yang valid.";
  } else {
    const selisih = Math.round((uangBayar - totalAkhir) * 100) / 100;
    if (selisih >= 0) {
      change.value = currency.format(selisih);
      return;
    }
    statusBayar.textContent = "Uang belum mencukupi. Kurang " + currency.format(-selisih) + ".";
  }
  bayarInput.setAttribute("aria-invalid", "true");
  statusBayar.hidden = false;
}

function renderCart() {
  cartBody.replaceChildren();
  if (!cart.length) {
    const cell = cartBody.insertRow().insertCell();
    cell.colSpan = 6;
    cell.className = "empty";
    cell.textContent = "Keranjang kosong. Tambahkan barang untuk mulai.";
  }

  cart.forEach((item, index) => {
    const row = cartBody.insertRow();
    const values = [index + 1, item.nama, currency.format(item.harga), item.qty, currency.format(subtotal(item))];
    values.forEach((value) => { row.insertCell().textContent = value; });

    const removeButton = document.createElement("button");
    removeButton.type = "button";
    removeButton.className = "danger";
    removeButton.textContent = "Hapus";
    removeButton.setAttribute("aria-label", "Hapus " + item.nama);
    removeButton.addEventListener("click", () => {
      cart.splice(index, 1);
      saveCart();
      renderCart();
      const nextButton = cartBody.querySelectorAll("button")[Math.min(index, cart.length - 1)];
      (nextButton ?? fields.nama).focus();
    });
    row.insertCell().append(removeButton);
  });

  const total = Math.round(cart.reduce((jumlah, item) => jumlah + subtotal(item), 0) * 100) / 100;
  const diskon = total >= 50000 ? Math.round(total * 10) / 100 : 0;
  totalAkhir = Math.round((total - diskon) * 100) / 100;

  document.querySelector("#cart-count").textContent = cart.length + " barang";
  document.querySelector("#total").textContent = currency.format(total);
  document.querySelector("#diskon").textContent = currency.format(diskon);
  document.querySelector("#total-akhir").textContent = currency.format(totalAkhir);
  bayarInput.disabled = !cart.length;
  updatePayment();
}

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const item = {
    nama: fields.nama.value.trim(),
    harga: fields.harga.valueAsNumber,
    qty: fields.qty.valueAsNumber,
  };
  const errors = validateItem(item);
  const cartInCents = cart.reduce((sum, row) => sum + Math.round(row.harga * row.qty * 100), 0);
  const nextInCents = cartInCents + Math.round(item.harga * item.qty * 100);
  if (!errors.harga && !errors.qty && !Number.isSafeInteger(nextInCents)) {
    errors.harga = "Nominal transaksi terlalu besar.";
  }

  Object.keys(fields).forEach((name) => setError(name, errors[name]));
  const firstInvalid = Object.keys(errors)[0];
  if (firstInvalid) {
    fields[firstInvalid].focus();
    return;
  }

  cart.push(item);
  saveCart();
  form.reset();
  renderCart();
  fields.nama.focus();
});

Object.entries(fields).forEach(([name, input]) => {
  input.addEventListener("input", () => setError(name));
});
bayarInput.addEventListener("input", updatePayment);
resetButton.addEventListener("click", () => {
  cart = [];
  form.reset();
  bayarInput.value = "";
  Object.keys(fields).forEach((name) => setError(name));
  saveCart();
  renderCart();
  fields.nama.focus();
});

renderCart();
