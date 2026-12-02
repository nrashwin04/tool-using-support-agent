import sqlite3

def initialize_db():
    connection=sqlite3.connect("data/northstar_support.db")
    connection.execute("PRAGMA foreign_keys = ON")
    
    connection.execute("""
        CREATE TABLE IF NOT EXISTS customers(
            cust_id TEXT PRIMARY KEY,
            cust_name TEXT NOT NULL
        )
    """)
    
    connection.execute("""
        CREATE TABLE IF NOT EXISTS orders(
            ord_id TEXT PRIMARY KEY,
            cust_id TEXT NOT NULL,
            model_name TEXT NOT NULL,
            purchase_date TEXT NOT NULL,
            FOREIGN KEY (cust_id) REFERENCES customers (cust_id)
        )
    """)
    
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tickets(
            tic_id TEXT PRIMARY KEY,
            ord_id TEXT NOT NULL,
            cust_question TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (ord_id) REFERENCES orders (ord_id)
        )
    """)
    
    connection.commit()
    connection.close()
    
if __name__ == "__main__":
    initialize_db()