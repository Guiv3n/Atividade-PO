import os
import psycopg2
from psycopg2 import Error

# Força o cliente do PostgreSQL a conversar em UTF8 antes mesmo da conexão abrir,
# o que impede o driver de travar caso o banco envie mensagens de erro com acentos.
os.environ['PGCLIENTENCODING'] = 'utf-8'

class DatabaseConfig:
    @staticmethod
    def get_connection():
        try:
            conexao = psycopg2.connect(
                user = "postgres",
                password = "postgres",
                host = "localhost",
                port = "5432",
                database = "db_lpoo_locadora_veiculos"
            )
            return conexao
        except Error as e:
            print(f"Erro ao conectar o banco de dados: {e}")
            return None