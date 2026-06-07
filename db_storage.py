import sqlite3
from datetime import datetime

DB_NAME = "etech_os.db"

def inicializar_banco():
    """Cria as tabelas caso elas não existam (Prepara o terreno para clientes!)"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Tabela de Clientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT
        )
    ''')
    
    # Tabela de Ordens de Serviço (Relacionada ao cliente)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ordens_servico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            aparelho TEXT,
            defeito TEXT,
            status TEXT,
            data_entrada TEXT,
            data_saida TEXT,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    ''')
    conn.commit()
    conn.close()

def registrar_nova_os(nome_cliente, aparelho, defeito, status):
    """Salva a OS e, se o cliente for novo, já cria ele no banco."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 1. Verifica/Salva o Cliente (Simples para começar)
    cursor.execute('INSERT INTO clientes (nome) VALUES (?)', (nome_cliente,))
    cliente_id = cursor.lastrowid # Pega o ID que acabou de ser gerado
    
    # 2. Salva a O.S.
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
    cursor.execute('''
        INSERT INTO ordens_servico (cliente_id, aparelho, defeito, status, data_entrada)
        VALUES (?, ?, ?, ?, ?)
    ''', (cliente_id, aparelho, defeito, status, data_atual))
    
    os_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return os_id, data_atual # Retorna o Nº da O.S. e a data para a impressora!