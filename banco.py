import sqlite3

DB = "clientes.db"


def conectar():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabela():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                nome       TEXT NOT NULL,
                email      TEXT NOT NULL UNIQUE,
                telefone   TEXT,
                cidade     TEXT,
                ativo      INTEGER NOT NULL DEFAULT 1,
                criado_em  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


# ---------- Operações ----------

def listar(busca=""):
    conn = conectar()
    if busca:
        rows = conn.execute(
            "SELECT * FROM clientes WHERE nome LIKE ? OR email LIKE ? ORDER BY nome",
            (f"%{busca}%", f"%{busca}%"),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM clientes ORDER BY nome").fetchall()
    conn.close()
    return rows


def buscar_por_id(cliente_id):
    conn = conectar()
    row = conn.execute("SELECT * FROM clientes WHERE id = ?", (cliente_id,)).fetchone()
    conn.close()
    return row


def inserir(nome, email, telefone, cidade):
    conn = conectar()
    try:
        conn.execute(
            "INSERT INTO clientes (nome, email, telefone, cidade) VALUES (?, ?, ?, ?)",
            (nome, email, telefone, cidade),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def atualizar(cliente_id, nome, email, telefone, cidade):
    conn = conectar()
    try:
        conn.execute(
            "UPDATE clientes SET nome=?, email=?, telefone=?, cidade=? WHERE id=?",
            (nome, email, telefone, cidade, cliente_id),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def excluir(cliente_id):
    conn = conectar()
    conn.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
    conn.commit()
    conn.close()


def alternar_ativo(cliente_id):
    conn = conectar()
    conn.execute(
        "UPDATE clientes SET ativo = 1 - ativo WHERE id = ?", (cliente_id,)
    )
    conn.commit()
    conn.close()