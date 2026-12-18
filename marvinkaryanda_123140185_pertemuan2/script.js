"use strict";

const STORAGE_KEY = "paw-dashboard.tasks";
const WEATHER_URL = "https://api.open-meteo.com/v1/forecast?latitude=-5.36&longitude=105.31&current=temperature_2m,weather_code";

const escapeText = (value) => String(value).replace(/[&<>"']/g, (character) => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
}[character]));
const formatDate = (date) => new Intl.DateTimeFormat("id-ID", { dateStyle: "long" })
  .format(new Date(date + "T00:00:00"));
const compareDeadline = (first, second) => Number(first.done) - Number(second.done)
  || first.deadline.localeCompare(second.deadline);
const weatherDescription = (code) => {
  if (code === 0) return "Cerah";
  if (code <= 3) return "Berawan";
  if (code <= 48) return "Berkabut";
  if (code <= 57) return "Gerimis";
  if (code <= 67 || (code >= 80 && code <= 82)) return "Hujan";
  if (code >= 95) return "Badai petir";
  return "Cuaca berubah";
};

class TaskItem {
  constructor({ id, title, course, deadline, done = false }) {
    this.id = id;
    this.title = title;
    this.course = course;
    this.deadline = deadline;
    this.done = done;
  }
}

class DashboardApp {
  constructor() {
    this.form = document.querySelector("#task-form");
    this.list = document.querySelector("#task-list");
    this.error = document.querySelector("#form-error");
    this.storageStatus = document.querySelector("#storage-status");
    this.weather = document.querySelector("#weather");
    this.refreshWeather = document.querySelector("#refresh-weather");
    this.tasks = this.loadTasks();
    this.editingId = null;

    this.form.addEventListener("submit", (event) => this.saveFromForm(event));
    this.form.addEventListener("input", () => {
      this.error.hidden = true;
      for (const field of this.form.querySelectorAll("[aria-invalid]")) {
        field.removeAttribute("aria-invalid");
      }
    });
    this.form.querySelector("#cancel").addEventListener("click", () => this.resetForm());
    this.list.addEventListener("click", (event) => this.handleTaskAction(event));
    this.refreshWeather.addEventListener("click", () => this.loadWeather());
    this.render();
    this.loadWeather();
  }

  loadTasks() {
    try {
      const data = JSON.parse(localStorage.getItem(STORAGE_KEY) ?? "[]");
      if (!Array.isArray(data)) throw new TypeError("Daftar tugas bukan array.");
      return data
        .filter((task) => task && typeof task.id === "string"
          && typeof task.title === "string" && typeof task.course === "string"
          && typeof task.done === "boolean" && /^\d{4}-\d{2}-\d{2}$/.test(task.deadline)
          && Number.isFinite(new Date(task.deadline + "T00:00:00").getTime()))
        .map((task) => new TaskItem(task));
    } catch {
      this.storageStatus.textContent = "Daftar tugas tersimpan tidak bisa dibaca.";
      return [];
    }
  }

  setTasks(tasks) {
    this.tasks = tasks;
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
      this.storageStatus.textContent = "";
    } catch {
      this.storageStatus.textContent = "Perubahan hanya tersedia selama halaman ini terbuka.";
    }
    this.render();
  }

  saveFromForm(event) {
    event.preventDefault();
    const { title, course, deadline } = Object.fromEntries(new FormData(this.form));
    const data = { title: title.trim(), course: course.trim(), deadline };
    const invalid = Object.keys(data).find((key) => !data[key] || !this.form.elements[key].validity.valid);
    if (invalid) {
      this.error.textContent = "Isi judul, mata kuliah, dan tenggat dengan benar.";
      this.error.hidden = false;
      this.form.elements[invalid].setAttribute("aria-invalid", "true");
      this.form.elements[invalid].focus();
      return;
    }

    if (this.editingId === null) {
      const id = globalThis.crypto?.randomUUID?.() ?? String(Date.now()) + Math.random();
      this.setTasks([...this.tasks, new TaskItem({ ...data, id })]);
    } else {
      this.setTasks(this.tasks.map((task) => (
        task.id === this.editingId ? new TaskItem({ ...task, ...data }) : task
      )));
    }
    this.resetForm();
  }

  resetForm() {
    this.editingId = null;
    this.form.reset();
    this.error.hidden = true;
    for (const field of this.form.querySelectorAll("[aria-invalid]")) {
      field.removeAttribute("aria-invalid");
    }
    this.form.querySelector("#cancel").hidden = true;
    this.form.querySelector("button[type=submit]").textContent = "Tambah tugas";
    this.form.elements.title.focus();
  }

  handleTaskAction(event) {
    const button = event.target.closest("button[data-action]");
    if (!button) return;
    const task = this.tasks.find(({ id }) => id === button.dataset.id);
    if (!task) return;

    switch (button.dataset.action) {
      case "edit":
        this.editingId = task.id;
        for (const key of ["title", "course", "deadline"]) this.form.elements[key].value = task[key];
        this.error.hidden = true;
        for (const field of this.form.querySelectorAll("[aria-invalid]")) {
          field.removeAttribute("aria-invalid");
        }
        this.form.querySelector("#cancel").hidden = false;
        this.form.querySelector("button[type=submit]").textContent = "Simpan perubahan";
        this.form.elements.title.focus();
        break;
      case "delete":
        this.setTasks(this.tasks.filter(({ id }) => id !== task.id));
        if (task.id === this.editingId) this.resetForm();
        else this.list.focus();
        break;
      case "toggle":
        this.setTasks(this.tasks.map((item) => (
          item.id === task.id ? new TaskItem({ ...item, done: !item.done }) : item
        )));
        Array.from(this.list.querySelectorAll('button[data-action="toggle"]'))
          .find((next) => next.dataset.id === task.id)?.focus();
        break;
    }
  }

  render() {
    let open = 0;
    const sorted = [...this.tasks].sort(compareDeadline);
    this.list.innerHTML = sorted.map(({ id, title, course, deadline, done }) => {
      if (!done) open++;
      return `
        <li class="task ${done ? "done" : ""}">
          <button type="button" class="toggle" data-action="toggle" data-id="${escapeText(id)}"
            aria-label="${done ? "Buka kembali" : "Selesaikan"} ${escapeText(title)}"
            aria-pressed="${done}">${done ? "✓" : "○"}</button>
          <div class="task-info">
            <h3>${escapeText(title)}</h3>
            <p>${escapeText(course)} <span aria-hidden="true">·</span> <time datetime="${deadline}">${formatDate(deadline)}</time></p>
          </div>
          <div class="task-actions">
            <button type="button" data-action="edit" data-id="${escapeText(id)}" aria-label="Edit ${escapeText(title)}">Edit</button>
            <button type="button" data-action="delete" data-id="${escapeText(id)}" aria-label="Hapus ${escapeText(title)}">Hapus</button>
          </div>
        </li>`;
    }).join("");
    document.querySelector("#empty").hidden = this.tasks.length > 0;
    document.querySelector("#open-count").textContent = open;
    document.querySelector("#done-count").textContent = this.tasks.length - open;
  }

  async loadWeather() {
    this.refreshWeather.disabled = true;
    this.weather.textContent = "Memuat cuaca…";
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 7000);
    try {
      const response = await fetch(WEATHER_URL, { signal: controller.signal });
      if (!response.ok) throw new Error("Gagal mengambil data cuaca.");
      const { current } = await response.json();
      if (!Number.isFinite(current?.temperature_2m) || !Number.isInteger(current.weather_code)) {
        throw new Error("Data cuaca tidak lengkap.");
      }
      this.weather.textContent = `${current.temperature_2m.toLocaleString("id-ID")} °C · ${weatherDescription(current.weather_code)}`;
    } catch {
      this.weather.textContent = "Cuaca belum tersedia.";
    } finally {
      clearTimeout(timer);
      this.refreshWeather.disabled = false;
    }
  }
}

new DashboardApp();
