import os
import sys
from unittest.mock import Mock, patch
import pytest
import requests
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import ibge  # noqa: E402


def test_normalizar_e_ordenar():
    response = Mock()
    response.json.return_value = [
        {'id': 2927408, 'nome': 'Salvador', 'regiao-imediata': {'nome': 'Salvador'}},
        {'id': 2905701, 'nome': 'Camaçari', 'regiao-imediata': {'nome': 'Salvador'}}]
    with patch('ibge.requests.get', return_value=response):
        dados = ibge.municipios()
    assert dados[0]['municipio'] == 'Camaçari'
    assert dados[1] == dict(codigo_ibge=2927408, municipio='Salvador', estado='Bahia',
                           regiao='Nordeste', regiao_imediata='Salvador')


def test_fora_da_bahia():
    with pytest.raises(ValueError):
        ibge.normalizar({'id': 123, 'nome': 'Teste'})


def test_timeout():
    with patch('ibge.requests.get', side_effect=requests.Timeout):
        with pytest.raises(requests.Timeout):
            ibge.municipios()
