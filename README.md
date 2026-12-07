# Sistema de Gerenciamento de Eventos Acadêmicos (v3.0.0)

API REST desenvolvida em **FastAPI** para gerenciar eventos acadêmicos, categorias, inscrições, favoritos e emissão/validação de certificados. A versão **3.0.0** consolida os **26 Requisitos Funcionais (RF01–RF26)**, as regras de negócio do domínio, autenticação via **JWT**, controle de acesso baseado em perfis (**RBAC**), persistência em nuvem com **Turso/libSQL** e suíte de **20 testes automatizados** com **Pytest**.

## 1. Problema de Negócio e Objetivo
- **Problema de negócio:** Centralizar o cadastro e a divulgação de eventos acadêmicos, o controle de inscrições e limites de vagas, o gerenciamento de favoritos pelos participantes e a emissão/validação de certificados com segurança e rastreabilidade.
- **Objetivo da aplicação:** Entregar uma API REST modular, documentada e confiável em produção, com regras de negócio aplicadas no back-end, proteção de rotas por autenticação e perfil, e persistência contínua em nuvem.

## 2. Evolução entre a 1.ª e a 2.ª Unidade
- **1.ª Versão (MVP v2.0.0):** Concepção técnica e execução local (`http://127.0.0.1:8000`) com FastAPI, SQLAlchemy, Alembic, SQLite local (`eventos.db`), as 6 entidades do domínio e base inicial de rotas e JWT.
- **Entrega Final (v3.0.0):** Publicação em produção no Render com **HTTPS**, migração da persistência em nuvem para **Turso/libSQL** (`eventos-db`), consolidação do **RBAC** e posse de recursos, refatoração modular, documentação interativa atualizada (`/docs` e `/redoc`) e suíte de **20 testes automatizados** com **Pytest**.

## 3. Links de Produção e Documentação
- **Repositório GitHub (v3.0.0):** https://github.com/17251354-collab/backend-sistema-eventos-IJKR
- **API Publicada (HTTPS):** https://backend-sistema-eventos-ijkr.onrender.com
- **Documentação Swagger:** https://backend-sistema-eventos-ijkr.onrender.com/docs

## 4. Integrantes e Responsabilidades Técnicas

- **João Vinicius Ferreira:** Desenvolvimento da primeira parte da API.
- **Roselí Maria do Nascimento:** Desenvolvimento da segunda parte da API, deploy da aplicação e do banco em nuvem.
- **Kamylle da Silva Alves de Almeida:** Modelagem e criação dos modelos de banco de dados.
- **Igor Philipo Silva:** Testes de todas as rotas da API.
- **Orientador:** Victor Henrique
- **Local / Ano:** Recife — PE, 2026

## 5. Tecnologias Utilizadas
- **Python 3.12+ & FastAPI:** Desenvolvimento da API REST, validação com Pydantic e documentação OpenAPI/Swagger.
- **SQLAlchemy & Alembic:** Mapeamento objeto-relacional (ORM) e controle de migrações/estrutura de tabelas.
- **Turso (libSQL) & SQLite:** Banco relacional em nuvem na produção (`eventos-db`) e SQLite local (`eventos.db` / `test.db`) no desenvolvimento e testes.
- **JWT & Bcrypt:** Autenticação com tokens bearer (`access_token` e `expires_in`) e hash seguro de senhas.
- **Pytest:** Execução da suíte de 20 testes automatizados (pytest -v), com 100% de aprovação e 85% de cobertura de código (acima do mínimo de 70% exigido).
- **Render:** Hospedagem da aplicação em produção com HTTPS.

## 6. Estrutura de Diretórios
```text
backend-sistema-eventos-IJKR/
├── alembic/
├── app/
│   ├── api/
│   │   └── v1/      # Rotas e endpoints da API REST sob /api/v1
│   ├── core/        # Configurações, segurança, JWT e dependências (RBAC)
│   ├── database/    # Conexão com SQLite (local/testes) e Turso/libSQL (produção)
│   ├── models/      # Modelos ORM (SQLAlchemy) das 6 entidades
│   └── schemas/     # Schemas de entrada e saída (Pydantic)
├── docs/
├── tests/           # Suíte de 20 testes automatizados (Pytest)
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt # Dependências do projeto
```

## 7. Principais Entidades e Relacionamentos

O sistema é estruturado em **6 entidades**:

- **Usuario:** Armazena dados do usuário, hash de senha, perfil (`admin`, `organizador`, `participante`) e status. Relaciona-se com eventos criados (como organizador), inscrições, certificados e favoritos.
- **Categoria:** Classifica os eventos acadêmicos e se relaciona com `Evento`.
- **Evento:** Representa o evento acadêmico (capacidade, datas, organizador, categoria) e se relaciona com `Inscricao` e `Favorito`.
- **Inscricao:** Vincula `Usuario` e `Evento`, controlando o estado da inscrição (ex.: ativa ou cancelada) e podendo gerar `Certificado`.
- **Certificado:** Vinculado à inscrição elegível, possui código único (`CERT-AAAA-NNNN`) e permite consulta e validação.
- **Favorito:** Vincula `Usuario` e `Evento` favoritado sem duplicidade.

## 8. Instalação, Variáveis de Ambiente e Execução

### 8.1 Instalação das dependências

```bash
git clone [https://github.com/17251354-collab/backend-sistema-eventos-IJKR.git](https://github.com/17251354-collab/backend-sistema-eventos-IJKR.git)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 8.2 Configuração das variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com base no `.env.example` (nunca versione o `.env` real no GitHub):

```env
DATABASE_URL=sqlite:///./eventos.db
TURSO_AUTH_TOKEN=
JWT_SECRET_KEY=sua_chave_secreta_aqui
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Em produção (Turso/libSQL), `DATABASE_URL` deve apontar para a URL `libsql://...` do banco e `TURSO_AUTH_TOKEN` deve conter o token de acesso do Turso.

### 8.3 Inicialização do banco de dados

Com o ambiente virtual ativo e as variáveis de ambiente configuradas, aplique as migrações/estrutura do banco com **Alembic** (`alembic upgrade head`) ou conforme a inicialização configurada no projeto.

### 8.4 Execução local da aplicação

```bash
uvicorn main:app --reload
```

- **API local:** `http://127.0.0.1:8000`
- **Swagger UI local:** `http://127.0.0.1:8000/docs`

### 8.5 Execução dos testes automatizados

```bash
pytest -v
```

## 9. Endpoints Principais (`/api/v1`)

- **Autenticação:** `POST /api/v1/auth/login` (autentica e retorna `access_token` JWT).
- **Usuários e Perfil:** `POST /api/v1/usuarios`, `GET /api/v1/usuarios`, `GET /api/v1/usuarios/me`, `PATCH /api/v1/usuarios/me`, `PUT /api/v1/usuarios/me/senha`.
- **Categorias:** `POST /api/v1/categorias` (e rotas de consulta/gestão de categorias).
- **Eventos:** `GET /api/v1/eventos`, `GET /api/v1/eventos/{evento_id}`, `POST /api/v1/eventos`, `PUT /api/v1/eventos/{evento_id}`, `DELETE /api/v1/eventos/{evento_id}`.
- **Inscrições e Participantes:** `POST /api/v1/eventos/{evento_id}/inscricoes`, `GET /api/v1/inscricoes`, `DELETE /api/v1/inscricoes/{inscricao_id}`, `GET /api/v1/eventos/{evento_id}/participantes`.
- **Certificados:** `POST /api/v1/inscricoes/{inscricao_id}/certificado`, `GET /api/v1/certificados/{certificado_id}`, `GET /api/v1/certificados/validar/{codigo}`.
- **Favoritos:** `POST /api/v1/eventos/{evento_id}/favoritos`, `GET /api/v1/favoritos`, `DELETE /api/v1/eventos/{evento_id}/favoritos`.

## 10. Perfis de Usuário e Permissões (RBAC)

- **Admin:** Gerencia usuários e categorias, exclui eventos e atua conforme as regras de autorização e autenticação.
- **Organizador:** Cadastra e altera os próprios eventos, consulta participantes dos seus eventos e emite certificados conforme as regras do domínio.
- **Participante:** Realiza e cancela suas próprias inscrições, consulta seus registros/certificados, gerencia seu perfil/senha e administra seus eventos favoritos.
- **Validação de certificado:** Consulta de validação por código (`CERT-AAAA-NNNN`) disponível para conferência de autenticidade.

## 11. Principais Regras de Negócio

- Bloquear cadastro de usuário com e-mail duplicado (`409`) e armazenar senhas com hash.
- Impedir auto-promoção de perfil e validar posse/responsabilidade sobre recursos (`403` quando sem permissão).
- Respeitar a capacidade máxima do evento e impedir inscrição ativa duplicada no mesmo evento (`409`).
- Realizar cancelamento lógico da inscrição (`status = "cancelada"`) e permitir reativação conforme as regras do evento.
- Emitir certificado apenas para inscrição ativa após a ocorrência do evento, gerando código único (`CERT-AAAA-NNNN`).
