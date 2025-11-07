from abc import ABC, abstractmethod
import sqlite3
import pandas as pd

class AtendimentoService(ABC):
    @abstractmethod
    def agendar_consulta(self, paciente_id, medico_id, data):
        pass

    @abstractmethod
    def listar_consultas(self):
        pass

class SQLiteAtendimentoService(AtendimentoService):
    def __init__(self, db_path):
        self.connection = sqlite3.connect(db_path)

    def agendar_consulta(self, paciente_id, medico_id, data):
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO consultas (paciente_id, medico_id, data) VALUES (?, ?, ?)",
            (paciente_id, medico_id, data)
        )
        self.connection.commit()

    def listar_consultas(self):
        query = "SELECT * FROM consultas"
        return pd.read_sql_query(query, self.connection)

    def __del__(self):
        self.connection.close()