"""Fonte de dados abertos: API de localidades do IBGE, UF 29."""
import requests

URL = 'https://servicodados.ibge.gov.br/api/v1/localidades/estados/29/municipios'


def normalizar(item):
    codigo = int(item['id'])
    if not 2900000 <= codigo <= 2999999:
        raise ValueError('Município fora da Bahia')
    imediata = item.get('regiao-imediata') or {}
    return {'codigo_ibge': codigo, 'municipio': item['nome'], 'estado': 'Bahia',
            'regiao': 'Nordeste', 'regiao_imediata': imediata['nome']}


def municipios():
    response = requests.get(URL, timeout=(4, 10))
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, list) or not payload:
        raise ValueError('Resposta do IBGE indisponível')
    return sorted((normalizar(item) for item in payload), key=lambda i: i['municipio'])
