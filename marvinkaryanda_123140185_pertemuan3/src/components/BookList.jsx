import PropTypes from "prop-types";
import { bookPropType, STATUSES } from "../books";

export default function BookList({ books, emptyMessage, onEdit, onDelete }) {
  if (!books.length) return <p className="empty">{emptyMessage}</p>;

  return (
    <ul className="book-list">
      {books.map((book) => (
        <li key={book.id} className="book">
          <div className="book-detail">
            <h3>{book.title}</h3>
            <p>{book.author}</p>
            <span className={"status " + book.status}>{STATUSES.find(({ id }) => id === book.status).label}</span>
          </div>
          <div className="book-actions">
            <button type="button" className="secondary" aria-label={"Edit " + book.title} onClick={() => onEdit(book)}>Edit</button>
            <button type="button" className="danger" aria-label={"Hapus " + book.title} onClick={() => onDelete(book.id)}>Hapus</button>
          </div>
        </li>
      ))}
    </ul>
  );
}

BookList.propTypes = {
  books: PropTypes.arrayOf(bookPropType).isRequired,
  emptyMessage: PropTypes.string.isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
};
