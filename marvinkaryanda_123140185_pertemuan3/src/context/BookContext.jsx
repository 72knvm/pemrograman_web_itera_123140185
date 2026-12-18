import { createContext, useContext } from "react";
import PropTypes from "prop-types";
import useLocalStorage from "../hooks/useLocalStorage";
import { isBook } from "../books";

export const BOOK_STORAGE_KEY = "paw-books.collection";
const BookContext = createContext(null);
const isBookList = (value) => Array.isArray(value) && value.every(isBook);

export function BookProvider({ children }) {
  const [books, setBooks, storageError] = useLocalStorage(BOOK_STORAGE_KEY, [], isBookList);

  function addBook(values) {
    const id = globalThis.crypto?.randomUUID?.() ?? String(Date.now()) + Math.random();
    setBooks((previous) => [...previous, { ...values, id }]);
  }

  function updateBook(id, values) {
    setBooks((previous) => previous.map((book) => (
      book.id === id ? { ...book, ...values, id } : book
    )));
  }

  function deleteBook(id) {
    setBooks((previous) => previous.filter((book) => book.id !== id));
  }

  return (
    <BookContext.Provider value={{ books, storageError, addBook, updateBook, deleteBook }}>
      {children}
    </BookContext.Provider>
  );
}

BookProvider.propTypes = { children: PropTypes.node.isRequired };

export function useBooks() {
  const context = useContext(BookContext);
  if (!context) throw new Error("useBooks perlu dipanggil di dalam BookProvider.");
  return context;
}
