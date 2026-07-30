# 🌏 Wanderlust — Tourism Management Website

An attractive travel/tourism website for **Incredible India**, built with
**Python (Flask)** and **SQLite**. Includes user accounts, travel packages,
hotel booking, an admin panel, plus a 3D globe and scroll animations.

## ✨ Modules
- **Home** – hero with a 3D rotating globe, animated counters, featured destinations & packages (public)
- **Destinations** – 15 top India tourist places, searchable & filterable *(login required)*
- **Travel Packages** – 6 curated tour packages with enquiry form *(login required)*
- **Hotel Booking** – 8 luxury hotels with room-request form *(login required)*
- **Contact** – contact form saved to the database (public)
- **Login / Signup** – user accounts with hashed passwords
- **Admin Panel** – add / edit / delete destinations & packages *(admin only)*
- **My Bookings** – each user sees their own trip & hotel requests

### 🔐 Access rules
Home and Contact are public. Destinations, Packages, Hotels and all booking
actions require a (free) account. The Admin panel requires an admin account.

### 👤 Demo admin login
```
Email:    admin@wanderlust.com
Password: admin123
```
Regular visitors can create their own account via **Sign Up**.

## 🖥️ Run locally (for class demo)
```bash
python -m venv venv
venv\Scripts\activate            # Windows
pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:5000**. The database is created and seeded on first run.

## ✨ 3D & animations
- **Three.js** rotating wireframe globe in the hero (vendored locally, works offline)
- **vanilla-tilt** 3D hover tilt on cards
- Scroll-reveal animations and animated stat counters (no external dependency)

## 🖼️ Adding your own images
Drop images into `static/images/`. Each destination/package/hotel references a
filename in `database/seed.sql` (e.g. `goa.jpg`). Use the same names, or tell us
the new names. Admins can also set the image filename when adding items.
To re-seed after editing `seed.sql`: delete `database/tourism.db` and restart.

## ☁️ Deploy to Vercel (next phase)
Scaffolding is ready (`api/index.py`, `vercel.json`). Because Vercel's filesystem
is read-only, writes need a cloud DB — we'll connect **Turso** (free,
SQLite-compatible) via `TURSO_DATABASE_URL` so the same code works online.

## 📁 Structure
```
travel_project/
├── app.py               # routes: auth, destinations, packages, hotels, admin
├── db.py                # SQLite layer (+ admin seeding)
├── api/index.py         # Vercel entry point
├── vercel.json
├── requirements.txt
├── database/            # schema.sql, seed.sql, tourism.db
├── templates/           # pages + templates/admin/*
└── static/
    ├── css/style.css
    ├── js/              # three.min.js, vanilla-tilt.min.js, main.js
    └── images/          # destination, package & hotel photos
```
