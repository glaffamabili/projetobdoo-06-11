import pytest
from src.models.paciente import Paciente

def test_criar_paciente():
    paciente = Paciente(nome="João", idade=30, historico_medico="Nenhum")
    assert paciente.nome == "João"
    assert paciente.idade == 30
    assert paciente.historico_medico == "Nenhum"

def test_atualizar_paciente():
    paciente = Paciente(nome="Maria", idade=25, historico_medico="Alergia")
    paciente.atualizar_historico("Alergia a pólen")
    assert paciente.historico_medico == "Alergia a pólen"

def test_repr_paciente():
    paciente = Paciente(nome="Carlos", idade=40, historico_medico="Diabetes")
    assert repr(paciente) == "Paciente(nome='Carlos', idade=40, historico_medico='Diabetes')"