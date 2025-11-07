from abc import ABC, abstractmethod
import sqlite3
from typing import List, Optional

class BaseRepository(ABC):
    @abstractmethod
    def create(self, entity):
        pass

    @abstractmethod
    def read(self, entity_id: int):
        pass

    @abstractmethod
    def update(self, entity):
        pass

    @abstractmethod
    def delete(self, entity_id: int):
        pass

    @abstractmethod
    def list(self) -> List:
        pass

class SQLiteRepository(BaseRepository):
    def __init__(self, db_name: str):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create(self, entity):
        # Implementar lógica para criar uma nova entidade no banco de dados
        pass

    def read(self, entity_id: int):
        # Implementar lógica para ler uma entidade do banco de dados
        pass

    def update(self, entity):
        # Implementar lógica para atualizar uma entidade no banco de dados
        pass

    def delete(self, entity_id: int):
        # Implementar lógica para deletar uma entidade do banco de dados
        pass

    def list(self) -> List:
        # Implementar lógica para listar todas as entidades do banco de dados
        pass

    def __del__(self):
        self.connection.close()