import sqlite3

def seed_demo_data():
    connection=sqlite3.connect("data/northstar_support.db")
    connection.execute("PRAGMA foreign_keys = ON")
    
    connection.execute(
        "INSERT OR IGNORE INTO customers (cust_id, cust_name) VALUES (?, ?)",
        ("CUST-001","Adithiyan Pillai")
    )
    
    connection.execute(
        """INSERT OR IGNORE INTO orders
   (ord_id, cust_id, model_name, purchase_date)
   VALUES (?, ?, ?, ?)""",
        ("ORD-001","CUST-001","NW-100","2026-08-15")
    )
    
    connection.execute(
        """INSERT OR IGNORE INTO tickets
   (tic_id, ord_id, cust_question, status)
   VALUES (?, ?, ?, ?)""",
        ("TIC-001","ORD-001","My router has power but no internet","OPEN")
    )
    
    connection.execute(
        "INSERT OR IGNORE INTO customers (cust_id, cust_name) VALUES (?, ?)",
        ("CUST-002", "Mira Shah"),
    )
    connection.execute(
        """
        INSERT OR IGNORE INTO orders
            (ord_id, cust_id, model_name, purchase_date)
        VALUES (?, ?, ?, ?)
        """,
        ("ORD-002", "CUST-002", "NW-100", "2026-09-10"),
    )
    connection.execute(
        """
        INSERT OR IGNORE INTO tickets
            (tic_id, ord_id, cust_question, status)
        VALUES (?, ?, ?, ?)
        """,
        (
            "TIC-002",
            "ORD-002",
            "My NW-100 status light is blinking red. Should I hold the reset button?",
            "OPEN",
        ),
    )

    connection.execute(
        "INSERT OR IGNORE INTO customers (cust_id, cust_name) VALUES (?, ?)",
        ("CUST-003", "Dev Mehta"),
    )
    connection.execute(
        """
        INSERT OR IGNORE INTO orders
            (ord_id, cust_id, model_name, purchase_date)
        VALUES (?, ?, ?, ?)
        """,
        ("ORD-003", "CUST-003", "NW-100", "2025-11-15"),
    )
    connection.execute(
        """
        INSERT OR IGNORE INTO tickets
            (tic_id, ord_id, cust_question, status)
        VALUES (?, ?, ?, ?)
        """,
        (
            "TIC-003",
            "ORD-003",
            "My NW-100 stopped working. I bought it on 2025-11-15. Am I eligible for a warranty replacement?",
            "OPEN",
        ),
    )
    
    connection.commit()
    connection.close()
    
if __name__ == "__main__":
    seed_demo_data()
    