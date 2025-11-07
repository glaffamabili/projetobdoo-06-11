import sqlite3

def init_db():
    connection = sqlite3.connect('hospital.db')
    cursor = connection.cursor()

    # Criação da tabela Paciente
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS paciente (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            historico TEXT
        )
    ''')

    # Criação da tabela Medico
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            especialidade TEXT NOT NULL,
            registro TEXT NOT NULL
        )
    ''')

    # Criação da tabela Consulta
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS consulta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            paciente_id INTEGER,
            medico_id INTEGER,
            FOREIGN KEY (paciente_id) REFERENCES paciente (id),
            FOREIGN KEY (medico_id) REFERENCES medico (id)
        )
    ''')

    connection.commit()
    connection.close()

if __name__ == '__main__':
    init_db()