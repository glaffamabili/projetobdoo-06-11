from abc import ABC, abstractmethod
import streamlit as st
import pandas as pd
from src.controllers.medico_controller import MedicoController

class MedicoView(ABC):
    @abstractmethod
    def display_medico_form(self):
        pass

    @abstractmethod
    def display_medico_list(self):
        pass

class StreamlitMedicoView(MedicoView):
    def __init__(self):
        self.controller = MedicoController()

    def display_medico_form(self):
        st.header("Cadastro de Médico")
        nome = st.text_input("Nome")
        especialidade = st.text_input("Especialidade")
        registro = st.text_input("Registro")

        if st.button("Adicionar Médico"):
            self.controller.add_medico(nome, especialidade, registro)
            st.success("Médico adicionado com sucesso!")

    def display_medico_list(self):
        st.header("Lista de Médicos")
        medicos = self.controller.get_all_medicos()
        if medicos:
            df = pd.DataFrame(medicos)
            st.dataframe(df)
        else:
            st.warning("Nenhum médico cadastrado.") 

def main():
    view = StreamlitMedicoView()
    view.display_medico_form()
    view.display_medico_list()

if __name__ == "__main__":
    main()