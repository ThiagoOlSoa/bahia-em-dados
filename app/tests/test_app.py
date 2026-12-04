"""Testes HTTP e integração em banco descartável, nunca na Aiven de produção."""
import os
import sys
from unittest.mock import patch, Mock
import pytest
import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import app, validar  # noqa: E402
import db  # noqa: E402
import ibge  # noqa: E402

SALVADOR = dict(codigo_ibge=2927408, municipio='Salvador', estado='Bahia',
                regiao='Nordeste', regiao_imediata='Salvador')
LAURO = dict(codigo_ibge=2919207, municipio='Lauro de Freitas', estado='Bahia',
             regiao='Nordeste', regiao_imediata='Salvador')


@pytest.fixture
def client():
    app.config['TESTING'] = True
    return app.test_client()


@pytest.fixture
def postgres(client, monkeypatch):
    url = os.getenv('CI_TEST_DB_URL', '')
    if url != 'postgresql://postgres:teste@localhost:5432/teste':
        pytest.skip('PostgreSQL descartável de CI não configurado')
    monkeypatch.setenv('AIVEN_DB_URL', url)
    db.ensure_schema()
    with db.cursor() as cur:
        cur.execute('TRUNCATE municipios RESTART IDENTITY')
    return client


def test_crud_completo(postgres):
    assert postgres.post('/municipios', data=SALVADOR).status_code == 302
    registro = postgres.get('/api/municipios').json[0]
    assert {k: registro[k] for k in SALVADOR} == SALVADOR
    item_id = registro['id']
    pagina = postgres.get('/').get_data(as_text=True)
    for valor in SALVADOR.values():
        assert str(valor) in pagina
    assert postgres.get(f'/municipios/{item_id}/editar').status_code == 200
    assert postgres.post(f'/municipios/{item_id}', data=LAURO).status_code == 302
    registro = postgres.get('/api/municipios').json[0]
    assert {k: registro[k] for k in LAURO} == LAURO
    assert postgres.post(f'/municipios/{item_id}/excluir').status_code == 302
    assert postgres.get('/api/municipios').json == []


def test_duplicado(postgres):
    assert postgres.post('/municipios', data=SALVADOR).status_code == 302
    assert postgres.post('/municipios', data=SALVADOR).status_code == 409


def test_inexistente(postgres):
    assert postgres.get('/municipios/999/editar').status_code == 404
    assert postgres.post('/municipios/999/excluir').status_code == 404


def test_health_real(postgres):
    assert postgres.get('/healthz').json == {'status': 'ok', 'database': 'connected'}


def test_health_sem_banco(client, monkeypatch):
    monkeypatch.delenv('AIVEN_DB_URL', raising=False)
    assert client.get('/healthz').status_code == 503


@pytest.mark.parametrize('campo,valor', [('codigo_ibge', 'abc'), ('codigo_ibge', 123),
    ('municipio', ''), ('estado', 'Sergipe'), ('regiao', 'Sul'), ('regiao_imediata', '')])
def test_validacao(campo, valor):
    with pytest.raises(ValueError):
        validar({**SALVADOR, campo: str(valor)})


def test_ibge(client):
    response = Mock()
    response.json.return_value = [{'id': 2927408, 'nome': 'Salvador',
                                   'regiao-imediata': {'nome': 'Salvador'}}]
    with patch('ibge.requests.get', return_value=response) as get:
        assert client.get('/api/ibge/municipios').json == [SALVADOR]
        assert get.call_args.args[0] == ibge.URL


def test_ibge_indisponivel(client):
    with patch('ibge.requests.get', side_effect=requests.Timeout):
        assert client.get('/api/ibge/municipios').status_code == 502


def test_formulario(client):
    with patch('db.ensure_schema'), patch('db.listar', return_value=[]):
        html = client.get('/').get_data(as_text=True)
    for campo in SALVADOR:
        assert f'name="{campo}"' in html
