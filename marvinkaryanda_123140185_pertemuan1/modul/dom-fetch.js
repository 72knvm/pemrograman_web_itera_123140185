"use strict";

(() => {
  const button = document.querySelector("#ambil");
  const daftar = document.querySelector("#hasil-fetch");
  const status = document.querySelector("#status-fetch");

  button.addEventListener("click", async () => {
    button.disabled = true;
    status.textContent = "Sedang memuat…";
    daftar.replaceChildren();
    try {
      const response = await fetch("https://jsonplaceholder.typicode.com/todos?_limit=3");
      if (!response.ok) throw new Error("Data gagal dimuat.");
      const tasks = await response.json();
      for (const task of tasks) {
        const item = document.createElement("li");
        item.textContent = task.title;
        daftar.append(item);
      }
      status.textContent = "Contoh data berhasil dimuat.";
    } catch {
      status.textContent = "Data belum bisa dimuat. Coba kembali saat online.";
    } finally {
      button.disabled = false;
    }
  });
})();
