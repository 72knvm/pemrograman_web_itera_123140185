import { useState } from "react";
import PropTypes from "prop-types";
import { bookPropType, STATUSES } from "../books";

const EMPTY_FORM = { title: "", author: "", status: "milik" };

export default function BookForm({ book = null, onSave, onCancel }) {
  const [values, setValues] = useState(book ?? EMPTY_FORM);
  const [errors, setErrors] = useState({});

  function change(event) {
    const { name, value } = event.target;
    setValues((previous) => ({ ...previous, [name]: value }));
    setErrors((previous) => ({ ...previous, [name]: undefined }));
  }

  function submit(event) {
    event.preventDefault();
    const { title, author, status } = values;
    const next = { title: title.trim(), author: author.trim(), status };
    const nextErrors = {};
    if (!next.title) nextErrors.title = "Judul buku wajib diisi.";
    if (!next.author) nextErrors.author = "Nama penulis wajib diisi.";
    setErrors(nextErrors);

    const first = Object.keys(nextErrors)[0];
    if (first) {
      event.currentTarget.elements[first].focus();
      return;
    }

    onSave(next);
    setValues(EMPTY_FORM);
  }

  return (
    <form onSubmit={submit} noValidate>
      <label htmlFor="book-title">Judul buku</label>
      <input id="book-title" name="title" value={values.title} onChange={change} required
        maxLength={160} aria-invalid={Boolean(errors.title)} aria-describedby={errors.title ? "title-error" : undefined} />
      {errors.title && <p className="error" id="title-error" role="alert">{errors.title}</p>}

      <label htmlFor="book-author">Penulis</label>
      <input id="book-author" name="author" value={values.author} onChange={change} required
        maxLength={100} aria-invalid={Boolean(errors.author)} aria-describedby={errors.author ? "author-error" : undefined} />
      {errors.author && <p className="error" id="author-error" role="alert">{errors.author}</p>}

      <label htmlFor="book-status">Status</label>
      <select id="book-status" name="status" value={values.status} onChange={change}>
        {STATUSES.map(({ id, label }) => <option key={id} value={id}>{label}</option>)}
      </select>

      <div className="form-actions">
        <button type="submit">{book ? "Simpan perubahan" : "Tambah buku"}</button>
        {book && <button className="secondary" type="button" onClick={onCancel}>Batal</button>}
      </div>
    </form>
  );
}

BookForm.propTypes = {
  book: bookPropType,
  onSave: PropTypes.func.isRequired,
  onCancel: PropTypes.func.isRequired,
};
