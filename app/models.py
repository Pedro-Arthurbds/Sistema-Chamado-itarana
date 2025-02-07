from app.db import conectar_bd

def buscar_chamados_ativos():
    conexao = conectar_bd()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM chamados WHERE ativo = 'S'")
    chamados = cursor.fetchall()
    cursor.close()
    conexao.close()
    return chamados

def abrir_chamado(nome, contato, setor, descricao, arquivo_blob):
    conexao = conectar_bd()
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO chamados (nome, contato, setor, descricao, arquivo)
        VALUES (%s, %s, %s, %s, %s)
    ''', (nome, contato, setor, descricao, arquivo_blob))
    conexao.commit()
    cursor.close()
    conexao.close()

def excluir_chamado(id):
    conexao = conectar_bd()
    cursor = conexao.cursor()
    cursor.execute("UPDATE chamados SET ativo = 'N' WHERE id = %s", (id,))
    conexao.commit()
    cursor.close()
    conexao.close()
