import { useMemo } from "react";
import { STATUSES } from "../books";

export default function useBookStats(books) {
  return useMemo(() => {
    const counts = Object.fromEntries(STATUSES.map(({ id }) => [id, 0]));
    for (const book of books) counts[book.status]++;
    return { total: books.length, counts };
  }, [books]);
}
