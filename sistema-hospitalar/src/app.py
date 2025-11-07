from flask import Flask
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # Aqui você pode criar as tabelas necessárias
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return "Bem-vindo ao Sistema Hospitalar!"

if __name__ == '__main__':
    init_db()
    app.run(debug=True)