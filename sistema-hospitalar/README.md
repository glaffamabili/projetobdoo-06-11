# Sistema Hospitalar

Este projeto é um sistema hospitalar desenvolvido em Python utilizando a arquitetura MVC (Model-View-Controller). O sistema permite o gerenciamento de pacientes e médicos, além de agendamentos de consultas.

## Estrutura do Projeto

A estrutura do projeto é a seguinte:

```
sistema-hospitalar
├── src
│   ├── main.py                # Ponto de entrada da aplicação
│   ├── app.py                 # Configuração da aplicação e rotas
│   ├── models                  # Modelos de dados
│   │   ├── __init__.py
│   │   ├── paciente.py         # Classe Paciente
│   │   ├── medico.py           # Classe Medico
│   │   └── consulta.py         # Classe Consulta
│   ├── controllers             # Controladores
│   │   ├── __init__.py
│   │   ├── paciente_controller.py  # Controlador de Pacientes
│   │   └── medico_controller.py    # Controlador de Médicos
│   ├── views                  # Interfaces de usuário
│   │   ├── __init__.py
│   │   ├── paciente_view.py    # Interface para gerenciar Pacientes
│   │   └── medico_view.py      # Interface para gerenciar Médicos
│   ├── repositories            # Repositórios de dados
│   │   ├── __init__.py
│   │   └── sqlite_repository.py # Repositório SQLite
│   ├── services                # Serviços de negócios
│   │   ├── __init__.py
│   │   └── atendimento_service.py # Lógica de atendimento
│   ├── interfaces              # Interfaces de repositório
│   │   └── base_repository.py   # Interface BaseRepository
│   └── db                     # Banco de dados
│       └── init_db.py         # Inicialização do banco de dados
├── requirements.txt            # Dependências do projeto
├── .gitignore                  # Arquivos a serem ignorados pelo Git
├── README.md                   # Documentação do projeto
└── tests                       # Testes unitários
    ├── __init__.py
    └── test_paciente.py        # Testes para a classe Paciente
```

## Instalação

Para instalar as dependências do projeto, execute o seguinte comando:

```
pip install -r requirements.txt
```

## Uso

Para iniciar a aplicação, execute o arquivo `main.py`:

```
python src/main.py
```

A aplicação será iniciada e você poderá interagir com a interface de usuário para gerenciar pacientes e médicos.