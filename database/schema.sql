-- Tourism Management Website — database schema

CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT NOT NULL,
    email         TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    is_admin      INTEGER DEFAULT 0,
    created_at    TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categories (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT UNIQUE NOT NULL,
    icon  TEXT
);

CREATE TABLE IF NOT EXISTS destinations (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    name              TEXT NOT NULL,
    slug              TEXT UNIQUE NOT NULL,
    category          TEXT NOT NULL,
    location          TEXT NOT NULL,
    price             INTEGER NOT NULL,
    duration          TEXT,
    rating            REAL DEFAULT 4.5,
    image             TEXT,
    short_description TEXT,
    long_description  TEXT,
    featured          INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS packages (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT NOT NULL,
    slug         TEXT UNIQUE NOT NULL,
    route        TEXT NOT NULL,
    price        INTEGER NOT NULL,
    duration     TEXT,
    rating       REAL DEFAULT 4.6,
    image        TEXT,
    description  TEXT,
    highlights   TEXT,
    featured     INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS hotels (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    name           TEXT NOT NULL,
    slug           TEXT UNIQUE NOT NULL,
    city           TEXT NOT NULL,
    location       TEXT,
    price_per_night INTEGER NOT NULL,
    rating         REAL DEFAULT 4.5,
    image          TEXT,
    description    TEXT,
    amenities      TEXT
);

CREATE TABLE IF NOT EXISTS bookings (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    destination_id INTEGER,
    user_id        INTEGER,
    name           TEXT NOT NULL,
    email          TEXT NOT NULL,
    phone          TEXT,
    travel_date    TEXT,
    guests         INTEGER DEFAULT 1,
    message        TEXT,
    created_at     TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hotel_bookings (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    hotel_id   INTEGER,
    user_id    INTEGER,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL,
    checkin    TEXT,
    checkout   TEXT,
    guests     INTEGER DEFAULT 1,
    rooms      INTEGER DEFAULT 1,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS messages (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL,
    subject    TEXT,
    body       TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
