from flask import Flask, render_template, request, redirect, flash, session
from app.models import buscar_chamados_ativos, abrir_chamado, excluir_chamado
from app.db import conectar_bd

def configure_routes(app):

    @app.route('/')
    def home():
        chamados = buscar_chamados_ativos()
        return render_template('pages/abrir_chamado.html', chamados=chamados)

    @app.route('/abrir_chamado', methods=['POST'])
    def abrir_chamado_route():
        nome = request.form['nome']
        contato = request.form['contato']
        setor = request.form['setor']
        descricao = request.form['descricao']
        arquivo = request.files['arquivo']
        
        arquivo_blob = arquivo.read() if arquivo else None

        abrir_chamado(nome, contato, setor, descricao, arquivo_blob)
        flash('Chamado aberto com sucesso!', 'success')
        return redirect('/')

    @app.route('/excluir_chamado/<int:id>', methods=['POST'])
    def excluir_chamado_route(id):
        excluir_chamado(id)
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
