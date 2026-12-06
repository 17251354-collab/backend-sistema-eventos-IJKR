def test_token_invalido_ou_malformado_401(test_client):
    response = test_client.get(
        "/api/v1/usuarios/me",
        headers={"Authorization": "Bearer token_invalido_123"},
    )
    assert response.status_code == 401


def test_cadastro_usuario_email_duplicado(test_client):
    payload = {
        "nome": "Duplicado Teste",
        "email": "duplicado_extra@teste.com",
        "senha": "123",
        "perfil": "participante",
    }
    primeira = test_client.post("/api/v1/usuarios", json=payload)
    assert primeira.status_code in (200, 201)

    segunda = test_client.post("/api/v1/usuarios", json=payload)
    assert segunda.status_code in (400, 409, 422)


def test_criar_evento_com_capacidade_invalida_422(test_client):
    test_client.post(
        "/api/v1/usuarios",
        json={
            "nome": "Org Validacao",
            "email": "org_val_extra@teste.com",
            "senha": "123",
            "perfil": "organizador",
        },
    )
    login = test_client.post(
        "/api/v1/auth/login",
        data={"username": "org_val_extra@teste.com", "password": "123"},
    )
    token = login.json()["access_token"]

    response = test_client.post(
        "/api/v1/eventos",
        json={
            "nome": "Evento Invalido",
            "descricao": "Capacidade negativa",
            "data_evento": "2027-06-01",
            "horario": "14:00",
            "local": "Lab",
            "capacidade": -5,
            "categoria_id": 1,
        },
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code in (400, 422)


def test_crud_consulta_e_listagem_de_eventos(test_client):
    test_client.post(
        "/api/v1/usuarios",
        json={
            "nome": "Org CRUD",
            "email": "org_crud_extra@teste.com",
            "senha": "123",
            "perfil": "organizador",
        },
    )
    login = test_client.post(
        "/api/v1/auth/login",
        data={"username": "org_crud_extra@teste.com", "password": "123"},
    )
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    cat = test_client.post(
        "/api/v1/categorias",
        json={"nome": "Cat CRUD Extra", "descricao": "Categoria de teste"},
        headers=headers,
    )
    categoria_id = cat.json().get("id", 1) if cat.status_code in (200, 201) else 1

    criacao = test_client.post(
        "/api/v1/eventos",
        json={
            "nome": "Workshop Pytest Extra",
            "descricao": "Teste de criacao e consulta",
            "data_evento": "2027-07-10",
            "horario": "10:00",
            "local": "Auditorio 1",
            "capacidade": 25,
            "categoria_id": categoria_id,
        },
        headers=headers,
    )
    assert criacao.status_code in (200, 201)
    evento = criacao.json()
    assert evento["nome"] == "Workshop Pytest Extra"

    if "id" in evento:
        consulta = test_client.get(f"/api/v1/eventos/{evento['id']}")
        assert consulta.status_code == 200
        assert consulta.json()["nome"] == "Workshop Pytest Extra"


def test_participante_sem_permissao_em_rota_restrita_ou_inexistente(test_client):
    test_client.post(
        "/api/v1/usuarios",
        json={
            "nome": "Part Acesso",
            "email": "part_acesso_extra@teste.com",
            "senha": "123",
            "perfil": "participante",
        },
    )
    login = test_client.post(
        "/api/v1/auth/login",
        data={"username": "part_acesso_extra@teste.com", "password": "123"},
    )
    token = login.json()["access_token"]

    response = test_client.delete(
        "/api/v1/eventos/999999",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code in (401, 403, 404)