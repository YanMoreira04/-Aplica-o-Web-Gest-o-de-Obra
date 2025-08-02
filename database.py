import sqlite3
def init_db():
    conn = sqlite3.connect('backlog.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS backlog (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            status TEXT NOT NULL,
            prazo DATE NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
if __name__ == '__main__':
    init_db()