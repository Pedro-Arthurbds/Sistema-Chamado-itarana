from flask import Flask, render_template, request, redirect, flash, session
import mysql.connector
import os
from config.db_config import DB_CONFIG 

app = Flask(__name__)
app.secret_key = 'supersecretkey'  

def conectar_bd():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def home():
    conexao = conectar_bd()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM chamados WHERE ativo = 'S'")
    chamados = cursor.fetchall()
    cursor.close()
    conexao.close()
    return render_template('pages/abrir_chamado.html', chamados=chamados)

@app.route('/abrir_chamado', methods=['POST'])
def abrir_chamado():
    nome = request.form['nome']
    contato = request.form['contato']
    setor = request.form['setor']
    descricao = request.form['descricao']
    arquivo = request.files['arquivo']
    
    arquivo_blob = None
    if arquivo:
        arquivo_blob = arquivo.read()

    conexao = conectar_bd()
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO chamados (nome, contato, setor, descricao, arquivo)
        VALUES (%s, %s, %s, %s, %s)
    ''', (nome, contato, setor, descricao, arquivo_blob))
    conexao.commit()
    cursor.close()
    conexao.close()

    flash('Chamado aberto com sucesso!', 'success')
    return redirect('/')

@app.route('/excluir_chamado/<int:id>', methods=['POST'])
def excluir_chamado(id):
    conexao = conectar_bd()
    cursor = conexao.cursor()
    cursor.execute("UPDATE CHAMDOS SET ATIVO = 'N' WHERE id = %s", (id,))
    conexao.commit()
    cursor.close()
    conexao.close()
    flash('Chamado excluído com sucesso!', 'success')
    return redirect('/')


@app.route('/aplics/chamado/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']
        
        conexao = conectar_bd()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        usuario_existente = cursor.fetchone()
        
        if usuario_existente:
            flash('Este e-mail já está cadastrado.', 'danger')
            cursor.close()
            conexao.close()
            return redirect('/cadastro')
        
        cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)", (nome, email, senha))
        conexao.commit()
        cursor.close()
        conexao.close()
        
        flash('Cadastro realizado com sucesso!', 'success')
        return redirect('/login')
    
    return render_template('pages/cadastro_user.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        
        conexao = conectar_bd()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE email = %s AND senha = %s", (email, senha))
        usuario = cursor.fetchone()
        cursor.close()
        conexao.close()
        
        if usuario:
            session['usuario_id'] = usuario['id']  
            session['usuario_nome'] = usuario['nome'] 
            flash('Login realizado com sucesso!', 'success')
            return redirect('/')
        else:
            flash('E-mail ou senha incorretos.', 'danger')
            
    return render_template('pages/login.html')


@app.route('/logout')
def logout():
    session.clear()
    
    flash('Você foi desconectado com sucesso.', 'success')
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
