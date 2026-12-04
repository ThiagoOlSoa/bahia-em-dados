"""Bahia em Dados — adaptação do CRUD Flask do Projeto 0."""
import os
import logging
import psycopg2
import requests
from flask import Flask, abort, jsonify, redirect, render_template, request, url_for
import db
import ibge

app = Flask(__name__)
app.logger.setLevel(logging.INFO)


def validar(form):
    try:
        codigo = int(form.get('codigo_ibge', ''))
    except (ValueError, TypeError):
        raise ValueError('Informe um código IBGE numérico.') from None
    if not 2900000 <= codigo <= 2999999:
        raise ValueError('O código deve ter sete dígitos e pertencer à Bahia (29).')
    dados = {'codigo_ibge': codigo}
    for campo, limite in [('municipio', 120), ('estado', 40), ('regiao', 40),
                          ('regiao_imediata', 120)]:
        valor = form.get(campo, '').strip()
        if not valor or len(valor) > limite:
            raise ValueError(f'Campo {campo} obrigatório, máximo {limite} caracteres.')
        dados[campo] = valor
    if dados['estado'] != 'Bahia' or dados['regiao'] != 'Nordeste':
        raise ValueError('Cadastre somente municípios da Bahia, região Nordeste.')
    return dados


@app.before_request
def preparar_banco():
    if request.endpoint in {'index', 'criar', 'editar', 'atualizar', 'excluir', 'api_itens'}:
        db.ensure_schema()


@app.errorhandler(psycopg2.Error)
@app.errorhandler(RuntimeError)
def banco_indisponivel(exc):
    app.logger.warning('Banco indisponível: %s', type(exc).__name__)
    return 'Banco indisponível. Confira a conexão e tente novamente.', 503


@app.errorhandler(psycopg2.errors.UniqueViolation)
def duplicado(exc):
    return 'Código IBGE já cadastrado. Edite o registro existente.', 409


@app.route('/')
def index():
    return render_template('index.html', itens=db.listar())


@app.route('/municipios', methods=['POST'])
def criar():
    try:
        dados = validar(request.form)
    except ValueError as exc:
        abort(400, str(exc))
    db.criar(dados)
    return redirect(url_for('index'))


@app.route('/municipios/<int:item_id>/editar')
def editar(item_id):
    item = db.buscar(item_id)
    if item is None:
        abort(404)
    return render_template('editar.html', item=item)


@app.route('/municipios/<int:item_id>', methods=['POST'])
def atualizar(item_id):
    try:
        dados = validar(request.form)
    except ValueError as exc:
        abort(400, str(exc))
    if not db.atualizar(item_id, dados):
        abort(404)
    return redirect(url_for('index'))


@app.route('/municipios/<int:item_id>/excluir', methods=['POST'])
def excluir(item_id):
    if not db.excluir(item_id):
        abort(404)
    return redirect(url_for('index'))


@app.route('/api/municipios')
def api_itens():
    return jsonify([{**i, 'criado_em': i['criado_em'].isoformat()} for i in db.listar()])


@app.route('/api/ibge/municipios')
def api_ibge():
    try:
        return jsonify(ibge.municipios())
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return jsonify(erro='IBGE indisponível. Você pode preencher o cadastro manualmente.'), 502


@app.route('/healthz')
def healthz():
    try:
        db.ping()
        return jsonify(status='ok', database='connected'), 200
    except Exception as exc:
        app.logger.warning('Health check falhou: %s', type(exc).__name__)
        return jsonify(status='erro', database='disconnected'), 503


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', '8080')))
