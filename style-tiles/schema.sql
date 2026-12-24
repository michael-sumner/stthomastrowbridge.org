CREATE TABLE IF NOT EXISTS choices (
  id TEXT PRIMARY KEY,
  sent_at TEXT NOT NULL,
  name TEXT NOT NULL,
  base TEXT NOT NULL,
  borrow TEXT NOT NULL,
  modern INTEGER, lively INTEGER, informal INTEGER, decorative INTEGER,
  works TEXT NOT NULL,
  avoid TEXT NOT NULL
);
