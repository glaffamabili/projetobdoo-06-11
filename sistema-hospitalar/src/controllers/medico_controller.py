class MedicoController:
    def __init__(self, medico_repository):
        self.medico_repository = medico_repository

    def adicionar_medico(self, nome, especialidade, registro):
        # Lógica para adicionar um médico
        pass

    def editar_medico(self, registro, nome=None, especialidade=None):
        # Lógica para editar um médico existente
        pass

    def listar_medicos(self):
        # Lógica para listar todos os médicos
        pass

    def remover_medico(self, registro):
        # Lógica para remover um médico
        pass