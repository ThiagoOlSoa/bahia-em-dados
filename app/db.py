"""Acesso ao PostgreSQL: CRUD de municípios, derivado do modelo do professor."""
import os
from contextlib import contextmanager, closing
import psycopg2
from psycopg2.extras import RealDictCursor

FIELDS = ('codigo_ibge', 'municipio', 'estado', 'regiao', 'regiao_imediata')
COLS = 'id, ' + ', '.join(FIELDS) + ', criado_em'


def get_connection():
    url = os.environ.get('AIVEN_DB_URL')
    if not url:
        raise RuntimeError('AIVEN_DB_URL não configurada')
    return psycopg2.connect(url, cursor_factory=RealDictCursor, connect_timeout=3)


@contextmanager
def cursor():
    with closing(get_connection()) as conn, conn:
        with conn.cursor() as cur:
            yield cur


def ensure_schema():
    with cursor() as cur:
        cur.execute('SELECT pg_advisory_xact_lock(39042026)')
        cur.execute('''CREATE TABLE IF NOT EXISTS municipios (
            id SERIAL PRIMARY KEY,
            codigo_ibge INTEGER NOT NULL UNIQUE CHECK (codigo_ibge BETWEEN 2900000 AND 2999999),
            municipio VARCHAR(120) NOT NULL,
            estado VARCHAR(40) NOT NULL CHECK (estado = 'Bahia'),
            regiao VARCHAR(40) NOT NULL CHECK (regiao = 'Nordeste'),
            regiao_imediata VARCHAR(120) NOT NULL,
            criado_em TIMESTAMPTZ NOT NULL DEFAULT now()
        )''')


def listar():
    with cursor() as cur:
        cur.execute(f'SELECT {COLS} FROM municipios ORDER BY municipio, id')
        return cur.fetchall()


def buscar(item_id):
    with cursor() as cur:
        cur.execute(f'SELECT {COLS} FROM municipios WHERE id = %s', (item_id,))
        return cur.fetchone()


def criar(dados):
    with cursor() as cur:
        cur.execute('INSERT INTO municipios (' + ', '.join(FIELDS) + ') '
                    'VALUES (%s, %s, %s, %s, %s) RETURNING id',
                    tuple(dados[k] for k in FIELDS))
        return cur.fetchone()['id']


def atualizar(item_id, dados):
    with cursor() as cur:
        cur.execute('UPDATE municipios SET ' + ', '.join(k + ' = %s' for k in FIELDS)
                    + ' WHERE id = %s', tuple(dados[k] for k in FIELDS) + (item_id,))
        return cur.rowcount > 0


def excluir(item_id):
    with cursor() as cur:
        cur.execute('DELETE FROM municipios WHERE id = %s', (item_id,))
        return cur.rowcount > 0


def ping():
    with cursor() as cur:
        cur.execute('SELECT 1')
