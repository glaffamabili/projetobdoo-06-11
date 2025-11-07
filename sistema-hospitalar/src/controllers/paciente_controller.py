from abc import ABC, abstractmethod
from models.paciente import Paciente
from repositories.sqlite_repository import SQLiteRepository

class PacienteController(ABC):
    def __init__(self):
        self.repository = SQLiteRepository()

    @abstractmethod
    def adicionar_paciente(self, nome, idade, historico):
        paciente = Paciente(nome=nome, idade=idade, historico=historico)
        self.repository.adicionar(paciente)

    @abstractmethod
    def editar_paciente(self, paciente_id, nome, idade, historico):
        paciente = Paciente(id=paciente_id, nome=nome, idade=idade, historico=historico)
        self.repository.editar(paciente)

    @abstractmethod
    def listar_pacientes(self):
        return self.repository.listar()