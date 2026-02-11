import sqlite3
import hashlib
from getpass import getpass

DB_NAME = "database.db"

def get_conn():
    return sqlite3.connect(DB_NAME)

def hash_password(password: str) -> str:
    
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def create_tables():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

def register_user():
    username = input("Usuário: ").strip()
    email = input("Email: ").strip()
    password = getpass("Senha: ")
    password2 = getpass("Confirme a senha: ")

    if password != password2:
        print("Senhas não conferem.")
        return

    conn = get_conn()
    cursor = conn.cursor()
    try:
        cursor.execute("""
        INSERT INTO users (username, email, password_hash)
        VALUES (?, ?, ?)
        """, (username, email, hash_password(password)))
        conn.commit()
        print("✅ Usuário criado com sucesso!")
    except sqlite3.IntegrityError as e:
        
        print("❌ Usuário ou email já existe.")
    finally:
        conn.close()

def login_user():
    username_or_email = input("Usuário ou Email: ").strip()
    password = getpass("Senha: ")

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id, username, email, password_hash
    FROM users
    WHERE username = ? OR email = ?
    """, (username_or_email, username_or_email))
    row = cursor.fetchone()
    conn.close()

    if not row:
        print("❌ Usuário não encontrado.")
        return

    user_id, username, email, password_hash_db = row
    if hash_password(password) == password_hash_db:
        print(f"✅ Login OK! Bem-vindo, {username} (id={user_id})")
    else:
        print("❌ Senha incorreta.")

def menu():
    create_tables()
    while True:
        print("\n=== MENU ===")
        print("1 - Registrar")
        print("2 - Login")
        print("3 - Sair")
        op = input("Escolha: ").strip()

        if op == "1":
            register_user()
        elif op == "2":
            login_user()
        elif op == "3":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()

