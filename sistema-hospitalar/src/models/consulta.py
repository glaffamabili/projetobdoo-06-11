class Consulta:
    def __init__(self, data, paciente, medico):
        self.data = data
        self.paciente = paciente
        self.medico = medico

    def __repr__(self):
        return f"Consulta(data={self.data}, paciente={self.paciente}, medico={self.medico})"