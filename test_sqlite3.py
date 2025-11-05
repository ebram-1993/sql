# importare librerie 
import sqlite3

# Connessione iniziale (opzionale, si può anche aprire solo nel main)
connection = sqlite3.connect("database.db")
cursor = connection.cursor()

# setup database
def get_connection(db_name):
    try:
        return sqlite3.connect(db_name)
    except Exception as e:
        print(" Error connecting to database:", e)

# Creazione tabella
def create_table(connection):
    query = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT UNIQUE
    );
    """

    try:
        with connection:
            connection.execute(query)
        print(" Table 'users' was created (if not exists).")
    except Exception as e:
        print(" Error creating table:", e)

# Inserimento utente
def insert_user(connection, name: str, age: int, email: str):
    query = "INSERT INTO users (name, age, email) VALUES (?, ?, ?)"
    try:
        with connection:
            connection.execute(query, (name, age, email))
        print(f" User '{name}' was added successfully.")
    except Exception as e:
        print(" Error inserting user:", e)

# Lettura utenti
def fetch_users(connection, condition: str = None):
    query = "SELECT * FROM users"
    if condition:
        query += f" WHERE {condition}"

    try:
        cursor = connection.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        return results
    except Exception as e:
        print(" Error fetching users:", e)
        return []

# Eliminazione utente
def delete_user(connection, user_id: int):
    query = "DELETE FROM users WHERE id = ?"
    try:
        with connection:
            connection.execute(query, (user_id,))
        print(f" User with ID {user_id} deleted successfully.")
    except Exception as e:
        print(" Error deleting user:", e)

# Aggiornamento email utente
def update_user(connection, user_id: int, email: str):
    query = "UPDATE users SET email = ? WHERE id = ?"
    try:
        with connection:
            connection.execute(query, (email, user_id))
        print(f" User with ID {user_id} has new email: {email}")
    except Exception as e:
        print(" Error updating user:", e)

# Programma principale
def main():
    connection = get_connection("database.db")
    create_table(connection)

    start = input("\nEnter option (add, delete, update, search, exit): ").strip().lower()

    if start == "add":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        email = input("Enter email: ")
        insert_user(connection, name, age, email)

    elif start == "search":
        print("\n All users:")
        users = fetch_users(connection)
        if users:
            for user in users:
                print(user)
        else:
            print(" No users found.")

    elif start == "delete":
        user_id = int(input("Enter user ID to delete: "))
        delete_user(connection, user_id)

    elif start == "update":
        user_id = int(input("Enter user ID to update: "))
        email = input("Enter new email: ")
        update_user(connection, user_id, email)

    elif start == "exit":
        print(" Exiting program.")
        connection.close()
        return

    else:
        print(" Invalid option.")

    # Dopo ogni operazione, mostra tutti gli utenti
    print("\n Current users:")
    for user in fetch_users(connection):
        print(user)

if __name__ == "__main__":
    main()
          