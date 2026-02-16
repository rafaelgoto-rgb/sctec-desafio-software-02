# Cadastro de Empreendimentos Catarinenses

## Descrição da solução

Aplicação **CRUD (Create, Read, Update, Delete)** desenvolvida para o desafio IA para DEVs (SCTEC). O sistema permite o gerenciamento de informações sobre empreendimentos e empreendedores no estado de Santa Catarina, funcionando como um protótipo para organização de dados de micro e pequenas empresas, startups e iniciativas de inovação no estado.

A solução foi implementada como **API REST** (back-end), permitindo cadastro, listagem, edição e remoção de registros de empreendimentos. Todos os campos obrigatórios do edital foram contemplados.

## Funcionalidades

- **Cadastro** de novos empreendimentos com validação dos campos obrigatórios.
- **Listagem** dos registros existentes com filtros e paginação.
- **Edição** das informações cadastradas.
- **Remoção** de registros (soft delete com status inativo).

## Campos implementados

| Campo                      | Tipo     | Obrigatório |
|---------------------------|----------|-------------|
| Nome do empreendimento    | texto    | Sim         |
| Nome do(a) empreendedor(a)| texto    | Sim         |
| Município de Santa Catarina | texto  | Sim         |
| Segmento de atuação       | enum     | Sim (Tecnologia, Comércio, Indústria, Serviços, Agronegócio) |
| E-mail ou meio de contato | texto    | Sim         |
| Status (ativo ou inativo) | booleano | Sim         |

## Tecnologias utilizadas

- **Linguagem:** Python 3.12
- **Framework web:** FastAPI
- **Banco de dados:** SQLite (desenvolvimento) / PostgreSQL (produção)
- **ORM:** SQLAlchemy 2.0
- **Validação:** Pydantic v2

## Estrutura do projeto

```
.
├── README.md
├── main.py              # Entrada da aplicação FastAPI
├── requirements.txt     # Dependências Python
├── models/              # Modelos de dados (SQLAlchemy/Pydantic)
├── routes/              # Endpoints da API (CRUD)
├── services/            # Lógica de negócio
└── database.py          # Configuração e sessão do banco
```

## Instruções para execução

1. **Clone o repositório** (após subir para o GitHub):
   ```bash
   git clone https://github.com/SEU_USUARIO/SEU_REPO.git
   cd SEU_REPO
   ```

2. **Crie um ambiente virtual e instale as dependências:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/macOS
   # ou: .venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

3. **Execute a API:**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

4. Acesse a documentação interativa em: `http://localhost:8000/docs`

## Vídeo pitch

Link para o vídeo de apresentação da solução (máximo 3 minutos):

**https://www.youtube.com/watch?v=EXEMPLO_VIDEO_PITCH**

No vídeo são apresentadas as funcionalidades do CRUD, a stack utilizada e as decisões técnicas adotadas.

---

*Desafio Prático de Software – IA para DEVs | SCTEC*
