# Veloce Storefront

Flask + MySQL e-commerce app with a Tailwind (CDN) storefront UI, email-OTP sign-up,
session cart, orders, invoices and Razorpay test payments. Same layout as the
ECommerce_Application project.

## Run
1. Create an empty MySQL database:  `CREATE DATABASE veloce_db;`
2. Copy `.env.example` to `.env` and fill in your MySQL password and `OTP_SECRET`.
   (Leave `SMTP_USER`/`SMTP_PASSWORD` empty to print the OTP in the terminal.)
3. `pip install -r requirements.txt`
4. `python app.py`  -> http://127.0.0.1:5000

On first start the tables are created and 8 demo products are added automatically.

## Layout
- `app.py` routes (home, products, cart, orders, login/register/verify)
- `database/` connection, table creation (`tables.py`), queries (`utilsDB.py`), demo data (`seed.py`)
- `payment.py` + `static/js/checkout.js` Razorpay checkout
- `utils.py` OTP + email helpers
- `templates/` base, home, login, register, verify, `user/` (products, product_details, cart, orders, invoice)

Product images may be full URLs (Unsplash) or files saved under `static/images/products/`.
