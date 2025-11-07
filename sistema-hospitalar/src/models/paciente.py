class Paciente:
    def __init__(self, nome: str, idade: int, historico_medico: str):
        self.nome = nome
        self.idade = idade
        self.historico_medico = historico_medico

    def __str__(self):
        return f"Paciente(nome={self.nome}, idade={self.idade}, historico_medico={self.historico_medico})"