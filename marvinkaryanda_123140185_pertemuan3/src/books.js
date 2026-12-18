import PropTypes from "prop-types";

export const STATUSES = [
  { id: "milik", label: "Dimiliki" },
  { id: "baca", label: "Sedang dibaca" },
  { id: "beli", label: "Ingin dibeli" },
];

export const statusPropType = PropTypes.oneOf(STATUSES.map(({ id }) => id));

export const bookPropType = PropTypes.shape({
  id: PropTypes.string.isRequired,
  title: PropTypes.string.isRequired,
  author: PropTypes.string.isRequired,
  status: statusPropType.isRequired,
});

export function isBook(value) {
  return Boolean(
    value && typeof value.id === "string" && typeof value.title === "string"
    && typeof value.author === "string" && STATUSES.some(({ id }) => id === value.status),
  );
}
