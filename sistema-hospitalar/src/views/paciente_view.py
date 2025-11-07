from abc import ABC, abstractmethod
import streamlit as st
import pandas as pd

class PacienteView(ABC):
    @abstractmethod
    def mostrar_pacientes(self, pacientes: pd.DataFrame):
        pass

    @abstractmethod
    def adicionar_paciente(self):
        pass

    @abstractmethod
    def editar_paciente(self, paciente_id: int):
        pass

class StreamlitPacienteView(PacienteView):
    def mostrar_pacientes(self, pacientes: pd.DataFrame):
        st.title("Gerenciamento de Pacientes")
        st.dataframe(pacientes)

    def adicionar_paciente(self):
        st.subheader("Adicionar Paciente")
        nome = st.text_input("Nome")
        idade = st.number_input("Idade", min_value=0)
        historico = st.text_area("Histórico Médico")
        if st.button("Adicionar"):
            # Lógica para adicionar paciente
            st.success(f"Paciente {nome} adicionado com sucesso!")

    def editar_paciente(self, paciente_id: int):
        st.subheader("Editar Paciente")
        # Lógica para buscar paciente pelo ID e editar
        st.success(f"Paciente {paciente_id} editado com sucesso!")