class Medico:
    def __init__(self, nome, especialidade, registro):
        self.nome = nome
        self.especialidade = especialidade
        self.registro = registro

    def __str__(self):
        return f"Dr. {self.nome}, Especialidade: {self.especialidade}, Registro: {self.registro}"