# API Hotel Pet

API feita em Python com FastAPI e banco de dados SQLite para o projeto Hotel Pet.

## Como executar

Abra o terminal na pasta `backend` e execute:

### 1. Criar ambiente virtual

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Iniciar a API

```bash
uvicorn main:app --reload
```

A API fica em `http://127.0.0.1:8000`.

A documentação interativa para testar as rotas fica em:
`http://127.0.0.1:8000/docs`

O arquivo `hotelpet.db` e as tabelas são criados automaticamente na primeira execução.

## Modelo do banco de dados

**tutores**
- `id`: inteiro, chave primária e gerada automaticamente
- `nome`: texto obrigatório
- `telefone`: texto obrigatório
- `cpf`, `email`, `nascimento`, `rua`, `numero`, `bairro`, `cidade`, `estado`, `cep`: textos opcionais

**pets**
- `id`: inteiro, chave primária e gerada automaticamente
- `nome`: texto obrigatório
- `especie`: texto obrigatório
- `tutorId`: inteiro opcional, chave estrangeira que referencia `tutores.id`

Um tutor pode estar relacionado a vários pets. Um pet pode ficar sem tutor vinculado.

## Endpoints

| Método | Rota | Função |
|---|---|---|
| GET | `/tutores` | listartutores |
| GET | `/pets` | listarpets |
| GET | `/tutores/{id}` | consultartutor por ID |
| GET | `/pets/{id}` | consultarpet por ID |
| POST | `/tutores` | criartutor |
| POST | `/pets` | criarpet |
| PATCH | `/tutores/{id}` | atualizatutor |
| PATCH | `/pets/{id}` | atualizapet |
| DELETE | `/tutores/{id}` | excluitutor |
| DELETE | `/pets/{id}` | excluipet |

## Exemplos de dados

Criar tutor (`POST /tutores`):
```json
{
  "nome": "Ana Oliveira",
  "telefone": "47999990001",
  "email": "ana@email.com",
  "cidade": "Araquari",
  "estado": "SC"
}
```

Criar pet (`POST /pets`):
```json
{
  "nome": "Luna",
  "especie": "Gato",
  "tutorId": 1
}
```

Atualizar tutor (`PATCH /tutores/1`):
```json
{
  "telefone": "47988887777"
}
```

Atualizar pet (`PATCH /pets/1`):
```json
{
  "nome": "Luna Maria"
}
```

## Observações

- Os IDs são gerados pelo banco; não precisam ser enviados no cadastro.
- As rotas de atualização usam PATCH, então só é necessário enviar os campos que serão alterados.
- Se o ID não existir, a API retorna erro `404`.
- Não é possível cadastrar ou vincular um pet a um `tutorId` que não exista.
- Para evitar deixar pets sem responsável por acidente, a exclusão de um tutor que ainda possui pets vinculados retorna `409`. Exclua ou desvincule os pets primeiro.
- O banco SQLite é separado do antigo `db.json` do JSON Server. Os dados antigos não são importados automaticamente.
