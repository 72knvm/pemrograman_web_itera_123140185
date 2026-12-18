import { useEffect, useState } from "react";

export default function useLocalStorage(key, initialValue, isValid) {
  const [storageError, setStorageError] = useState("");
  // Lazy initialization membaca data sekali sebelum UI dirender.
  const [value, setValue] = useState(() => {
    try {
      const stored = JSON.parse(localStorage.getItem(key));
      return isValid(stored) ? stored : initialValue;
    } catch {
      return initialValue;
    }
  });

  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(value));
      setStorageError("");
    } catch {
      setStorageError("Perubahan hanya tersimpan selama halaman ini terbuka.");
    }
  }, [key, value]);

  return [value, setValue, storageError];
}
