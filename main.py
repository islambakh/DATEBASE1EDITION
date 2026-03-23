import sqlite3 as sql


conn = sql.connect("test.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL
)
""")

conn.commit()
conn.close()



def add_product(name, price):
    conn = sql.connect("test.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        (name, price)
    )

    conn.commit()
    conn.close()

    print(f"Товар {name} успешно добавлен")


def read_products():
    conn = sql.connect("test.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    for product in products:
        print(product)

    conn.close()

def search_product(name):
    conn = sql.connect("test.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE name = ?",
        (name,)
    )

    result = cursor.fetchall()

    print("Результат поиска:", result)

    conn.close()



def update_product(id, new_name, new_price):
    conn = sql.connect("test.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE products SET name = ?, price = ? WHERE id = ?",
        (new_name, new_price, id)
    )

    conn.commit()
    conn.close()

    print("Товар обновлен")



def delete_product(name):
    conn = sql.connect("test.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE name = ?",
        (name,)
    )

    conn.commit()
    conn.close()

    print(f"{name} удален из базы")


