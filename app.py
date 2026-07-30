"""Tourism Management Website — Flask application.

Run locally:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000

Public pages: Home, Contact, Login, Signup.
Login required: Destinations, Packages, Hotels and all booking actions.
Admin only:    Admin panel (manage destinations & packages).

Default admin login -> email: admin@wanderlust.com  password: admin123
"""

import os
import re
from functools import wraps

from flask import (
    Flask, render_template, request, redirect, url_for, flash, session, abort
)
from werkzeug.security import generate_password_hash, check_password_hash

import db

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")

db.init_db()


# ---------------------------------------------------------------- helpers ----
def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "item"


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please sign up or log in to continue.", "error")
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("login", next=request.path))
        if not session.get("is_admin"):
            abort(403)
        return view(*args, **kwargs)
    return wrapped


@app.context_processor
def inject_user():
    return {
        "current_user": {
            "id": session.get("user_id"),
            "name": session.get("user_name"),
            "is_admin": session.get("is_admin"),
        }
    }


# ------------------------------------------------------------------- auth ----
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        if len(password) < 6:
            flash("Password must be at least 6 characters.", "error")
            return render_template("signup.html", name=name, email=email)
        if db.query("SELECT 1 FROM users WHERE email = ?", (email,), one=True):
            flash("An account with that email already exists. Try logging in.", "error")
            return render_template("signup.html", name=name, email=email)

        db.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, generate_password_hash(password)),
        )
        user = db.query("SELECT * FROM users WHERE email = ?", (email,), one=True)
        _login_user(user)
        flash(f"Welcome aboard, {name}! 🎉", "success")
        return redirect(url_for("destinations"))
    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        password = request.form["password"]
        user = db.query("SELECT * FROM users WHERE email = ?", (email,), one=True)
        if user and check_password_hash(user["password_hash"], password):
            _login_user(user)
            flash(f"Welcome back, {user['name']}! 👋", "success")
            nxt = request.args.get("next")
            return redirect(nxt or url_for("home"))
        flash("Invalid email or password.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))


def _login_user(user):
    session.clear()
    session["user_id"] = user["id"]
    session["user_name"] = user["name"]
    session["is_admin"] = bool(user["is_admin"])


# ----------------------------------------------------------------- public ----
@app.route("/")
def home():
    featured = db.query("SELECT * FROM destinations WHERE featured = 1 LIMIT 6")
    packages = db.query("SELECT * FROM packages WHERE featured = 1 LIMIT 3")
    categories = db.query("SELECT * FROM categories ORDER BY name")
    total = db.query("SELECT COUNT(*) AS c FROM destinations", one=True)["c"]
    return render_template(
        "home.html", featured=featured, packages=packages,
        categories=categories, total=total,
    )


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        db.execute(
            "INSERT INTO messages (name, email, subject, body) VALUES (?, ?, ?, ?)",
            (request.form["name"], request.form["email"],
             request.form.get("subject", ""), request.form.get("body", "")),
        )
        flash("Thanks for reaching out! We'll get back to you soon. 💌", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html")


# ----------------------------------------------------- destinations (auth) ----
@app.route("/destinations")
@login_required
def destinations():
    category = request.args.get("category", "").strip()
    q = request.args.get("q", "").strip()
    sql = "SELECT * FROM destinations WHERE 1 = 1"
    params = []
    if category:
        sql += " AND category = ?"
        params.append(category)
    if q:
        sql += " AND (name LIKE ? OR location LIKE ?)"
        params += [f"%{q}%", f"%{q}%"]
    sql += " ORDER BY featured DESC, name"
    items = db.query(sql, params)
    categories = db.query("SELECT * FROM categories ORDER BY name")
    return render_template("destinations.html", items=items,
                           categories=categories, active=category, q=q)


@app.route("/destination/<slug>", methods=["GET", "POST"])
@login_required
def detail(slug):
    dest = db.query("SELECT * FROM destinations WHERE slug = ?", (slug,), one=True)
    if not dest:
        return render_template("404.html"), 404
    if request.method == "POST":
        db.execute(
            """INSERT INTO bookings
               (destination_id, user_id, name, email, phone, travel_date, guests, message)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (dest["id"], session["user_id"], request.form["name"], request.form["email"],
             request.form.get("phone", ""), request.form.get("travel_date", ""),
             request.form.get("guests", 1), request.form.get("message", "")),
        )
        flash("Your booking enquiry has been submitted! We'll contact you soon. 🎉", "success")
        return redirect(url_for("detail", slug=slug))
    related = db.query(
        "SELECT * FROM destinations WHERE category = ? AND id != ? LIMIT 3",
        (dest["category"], dest["id"]))
    return render_template("detail.html", dest=dest, related=related)


# --------------------------------------------------------- packages (auth) ----
@app.route("/packages")
@login_required
def packages():
    items = db.query("SELECT * FROM packages ORDER BY featured DESC, price")
    return render_template("packages.html", items=items)


@app.route("/package/<slug>", methods=["GET", "POST"])
@login_required
def package_detail(slug):
    pkg = db.query("SELECT * FROM packages WHERE slug = ?", (slug,), one=True)
    if not pkg:
        return render_template("404.html"), 404
    if request.method == "POST":
        db.execute(
            """INSERT INTO bookings
               (destination_id, user_id, name, email, phone, travel_date, guests, message)
               VALUES (NULL, ?, ?, ?, ?, ?, ?, ?)""",
            (session["user_id"], request.form["name"], request.form["email"],
             request.form.get("phone", ""), request.form.get("travel_date", ""),
             request.form.get("guests", 1),
             f"[Package: {pkg['name']}] " + request.form.get("message", "")),
        )
        flash(f"Your enquiry for '{pkg['name']}' has been submitted! 🎉", "success")
        return redirect(url_for("package_detail", slug=slug))
    highlights = (pkg["highlights"] or "").split("|")
    return render_template("package_detail.html", pkg=pkg, highlights=highlights)


# ----------------------------------------------------------- hotels (auth) ----
@app.route("/hotels")
@login_required
def hotels():
    city = request.args.get("city", "").strip()
    sql = "SELECT * FROM hotels WHERE 1 = 1"
    params = []
    if city:
        sql += " AND city = ?"
        params.append(city)
    sql += " ORDER BY rating DESC"
    items = db.query(sql, params)
    cities = db.query("SELECT DISTINCT city FROM hotels ORDER BY city")
    return render_template("hotels.html", items=items, cities=cities, active=city)


@app.route("/hotel/<slug>", methods=["GET", "POST"])
@login_required
def hotel_detail(slug):
    hotel = db.query("SELECT * FROM hotels WHERE slug = ?", (slug,), one=True)
    if not hotel:
        return render_template("404.html"), 404
    if request.method == "POST":
        db.execute(
            """INSERT INTO hotel_bookings
               (hotel_id, user_id, name, email, checkin, checkout, guests, rooms)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (hotel["id"], session["user_id"], request.form["name"], request.form["email"],
             request.form.get("checkin", ""), request.form.get("checkout", ""),
             request.form.get("guests", 1), request.form.get("rooms", 1)),
        )
        flash(f"Room request for '{hotel['name']}' submitted! We'll confirm shortly. 🏨", "success")
        return redirect(url_for("hotel_detail", slug=slug))
    amenities = (hotel["amenities"] or "").split("|")
    return render_template("hotel_detail.html", hotel=hotel, amenities=amenities)


# ------------------------------------------------------ my bookings (auth) ----
@app.route("/bookings")
@login_required
def bookings():
    uid = session["user_id"]
    trips = db.query(
        """SELECT b.*, d.name AS dest_name FROM bookings b
           LEFT JOIN destinations d ON d.id = b.destination_id
           WHERE b.user_id = ? ORDER BY b.created_at DESC""", (uid,))
    stays = db.query(
        """SELECT hb.*, h.name AS hotel_name FROM hotel_bookings hb
           LEFT JOIN hotels h ON h.id = hb.hotel_id
           WHERE hb.user_id = ? ORDER BY hb.created_at DESC""", (uid,))
    return render_template("bookings.html", trips=trips, stays=stays)


# ------------------------------------------------------------------ admin ----
@app.route("/admin")
@admin_required
def admin_dashboard():
    stats = {
        "destinations": db.query("SELECT COUNT(*) c FROM destinations", one=True)["c"],
        "packages": db.query("SELECT COUNT(*) c FROM packages", one=True)["c"],
        "hotels": db.query("SELECT COUNT(*) c FROM hotels", one=True)["c"],
        "users": db.query("SELECT COUNT(*) c FROM users", one=True)["c"],
        "bookings": db.query("SELECT COUNT(*) c FROM bookings", one=True)["c"],
        "hotel_bookings": db.query("SELECT COUNT(*) c FROM hotel_bookings", one=True)["c"],
        "messages": db.query("SELECT COUNT(*) c FROM messages", one=True)["c"],
    }
    return render_template("admin/dashboard.html", stats=stats)


# ----- admin: destinations -----
@app.route("/admin/destinations")
@admin_required
def admin_destinations():
    items = db.query("SELECT * FROM destinations ORDER BY name")
    return render_template("admin/destinations.html", items=items)


@app.route("/admin/destinations/new", methods=["GET", "POST"])
@admin_required
def admin_destination_new():
    categories = db.query("SELECT name FROM categories ORDER BY name")
    if request.method == "POST":
        f = request.form
        db.execute(
            """INSERT INTO destinations
               (name, slug, category, location, price, duration, rating, image,
                short_description, long_description, featured)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (f["name"], slugify(f["name"]), f["category"], f["location"],
             f.get("price", 0) or 0, f.get("duration", ""), f.get("rating", 4.5) or 4.5,
             f.get("image", "placeholder.jpg") or "placeholder.jpg",
             f.get("short_description", ""), f.get("long_description", ""),
             1 if f.get("featured") else 0),
        )
        flash("Destination added. ✅", "success")
        return redirect(url_for("admin_destinations"))
    return render_template("admin/destination_form.html", dest=None, categories=categories)


@app.route("/admin/destinations/<int:dest_id>/edit", methods=["GET", "POST"])
@admin_required
def admin_destination_edit(dest_id):
    dest = db.query("SELECT * FROM destinations WHERE id = ?", (dest_id,), one=True)
    if not dest:
        abort(404)
    categories = db.query("SELECT name FROM categories ORDER BY name")
    if request.method == "POST":
        f = request.form
        db.execute(
            """UPDATE destinations SET name=?, category=?, location=?, price=?,
               duration=?, rating=?, image=?, short_description=?,
               long_description=?, featured=? WHERE id=?""",
            (f["name"], f["category"], f["location"], f.get("price", 0) or 0,
             f.get("duration", ""), f.get("rating", 4.5) or 4.5,
             f.get("image", "") or "placeholder.jpg",
             f.get("short_description", ""), f.get("long_description", ""),
             1 if f.get("featured") else 0, dest_id),
        )
        flash("Destination updated. ✅", "success")
        return redirect(url_for("admin_destinations"))
    return render_template("admin/destination_form.html", dest=dest, categories=categories)


@app.route("/admin/destinations/<int:dest_id>/delete", methods=["POST"])
@admin_required
def admin_destination_delete(dest_id):
    db.execute("DELETE FROM destinations WHERE id = ?", (dest_id,))
    flash("Destination deleted. 🗑️", "success")
    return redirect(url_for("admin_destinations"))


# ----- admin: packages -----
@app.route("/admin/packages")
@admin_required
def admin_packages():
    items = db.query("SELECT * FROM packages ORDER BY name")
    return render_template("admin/packages.html", items=items)


@app.route("/admin/packages/new", methods=["GET", "POST"])
@admin_required
def admin_package_new():
    if request.method == "POST":
        f = request.form
        db.execute(
            """INSERT INTO packages
               (name, slug, route, price, duration, rating, image, description, highlights, featured)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (f["name"], slugify(f["name"]), f["route"], f.get("price", 0) or 0,
             f.get("duration", ""), f.get("rating", 4.6) or 4.6,
             f.get("image", "placeholder.jpg") or "placeholder.jpg",
             f.get("description", ""), f.get("highlights", ""),
             1 if f.get("featured") else 0),
        )
        flash("Package added. ✅", "success")
        return redirect(url_for("admin_packages"))
    return render_template("admin/package_form.html", pkg=None)


@app.route("/admin/packages/<int:pkg_id>/edit", methods=["GET", "POST"])
@admin_required
def admin_package_edit(pkg_id):
    pkg = db.query("SELECT * FROM packages WHERE id = ?", (pkg_id,), one=True)
    if not pkg:
        abort(404)
    if request.method == "POST":
        f = request.form
        db.execute(
            """UPDATE packages SET name=?, route=?, price=?, duration=?, rating=?,
               image=?, description=?, highlights=?, featured=? WHERE id=?""",
            (f["name"], f["route"], f.get("price", 0) or 0, f.get("duration", ""),
             f.get("rating", 4.6) or 4.6, f.get("image", "") or "placeholder.jpg",
             f.get("description", ""), f.get("highlights", ""),
             1 if f.get("featured") else 0, pkg_id),
        )
        flash("Package updated. ✅", "success")
        return redirect(url_for("admin_packages"))
    return render_template("admin/package_form.html", pkg=pkg)


@app.route("/admin/packages/<int:pkg_id>/delete", methods=["POST"])
@admin_required
def admin_package_delete(pkg_id):
    db.execute("DELETE FROM packages WHERE id = ?", (pkg_id,))
    flash("Package deleted. 🗑️", "success")
    return redirect(url_for("admin_packages"))


@app.errorhandler(403)
def forbidden(_):
    return render_template("403.html"), 403


if __name__ == "__main__":
    app.run(debug=True, port=5000)
