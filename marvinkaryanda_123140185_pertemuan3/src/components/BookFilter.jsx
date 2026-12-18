import PropTypes from "prop-types";
import { STATUSES } from "../books";

export default function BookFilter({ query, status, onQueryChange, onStatusChange }) {
  return (
    <div className="filters">
      <div>
        <label htmlFor="search">Cari buku</label>
        <input id="search" type="search" value={query} placeholder="Judul atau penulis"
          onChange={(event) => onQueryChange(event.target.value)} />
      </div>
      <div>
        <label htmlFor="filter">Filter status</label>
        <select id="filter" value={status} onChange={(event) => onStatusChange(event.target.value)}>
          <option value="">Semua status</option>
          {STATUSES.map(({ id, label }) => <option key={id} value={id}>{label}</option>)}
        </select>
      </div>
    </div>
  );
}

BookFilter.propTypes = {
  query: PropTypes.string.isRequired,
  status: PropTypes.string.isRequired,
  onQueryChange: PropTypes.func.isRequired,
  onStatusChange: PropTypes.func.isRequired,
};
