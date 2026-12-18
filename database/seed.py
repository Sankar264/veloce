"""Seeds the PRODUCTS table with demo Veloce products the first time the app runs."""
from database.connection import DatabaseConnection

def img(photo, w=900):
    return f"https://images.unsplash.com/{photo}?auto=format&fit=crop&w={w}&q=80"

# name, category, description, stock, buy price, sale price (INR), unsplash photo id
DEMO_PRODUCTS = [
    ("Aero Commuter Backpack 24L", "Tech Carry", "Weatherproof 24-litre daypack with a magnetic roll-top, padded 16-inch laptop sleeve and a hidden quick-access pocket.", 25, 3200, 4999, "photo-1553062407-98eeb64c6a62"),
    ("Pulse Smartwatch Series 2", "Tech Carry", "Featherweight titanium watch with an always-on AMOLED display and a 10-day battery.", 15, 6500, 8999, "photo-1546868871-7041f2a55e12"),
    ("Halo ANC Wireless Headphones", "Tech Carry", "Adaptive noise cancelling, 40-hour battery and soft memory-foam cushions.", 20, 4800, 6999, "photo-1505740420928-5e560c06d30e"),
    ("Slate Ergonomic Wireless Mouse", "Workspace", "A sculpted, quiet-click mouse that pairs with three devices at once.", 40, 1100, 1999, "photo-1527864550417-7fd91fc51a46"),
    ("Tactile 75% Mechanical Keyboard", "Workspace", "Hot-swappable switches, a gasket-mounted plate and a solid aluminium case.", 18, 3600, 5499, "photo-1587829741301-dc798b83add3"),
    ("Monolith Aluminium Laptop Stand", "Workspace", "Raises your screen to eye level and folds flat to fit in a bag.", 30, 1300, 2499, "photo-1517336714731-489689fd1ca8"),
    ("Essential Heavyweight Tee", "Apparel", "260 gsm organic cotton with a boxy fit that keeps its shape wash after wash.", 60, 600, 1299, "photo-1521572163474-6864f9cf17ab"),
    ("Drift Everyday Hoodie", "Apparel", "Brushed-back fleece hoodie with a double-layer hood and no logos.", 35, 1500, 2999, "photo-1556821840-3a63f95609a7"),
]

def seed_products():
    """Insert demo products only when the table is empty. Returns how many were added."""
    db = DatabaseConnection(); cur = db.cursor()
    try:
        cur.execute("SELECT COUNT(*) FROM PRODUCTS")
        if cur.fetchone()[0]: return 0
        for name, cat, desc, qty, buy, sale, photo in DEMO_PRODUCTS:
            cur.execute(
                "INSERT INTO PRODUCTS(PRODUCTNAME,DESCRIPTION,CATEGORY,QUANTITY,BUYPRICE,SALEPRICE,IMGNAME,STOREDPATH,IS_ACTIVE) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,TRUE)",
                (name, desc, cat, qty, buy, sale, photo, img(photo)))
        db.commit(); return len(DEMO_PRODUCTS)
    finally:
        cur.close(); db.close()
