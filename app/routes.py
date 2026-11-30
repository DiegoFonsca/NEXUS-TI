
from flask import Blueprint, render_template, request, flash, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, current_user, login_required
from app import db
from app.models import Chamado, Usuario


main_bp = Blueprint('main', __name__)


# ==========================================
# PÁGINA INICIAL
# ==========================================

@main_bp.route('/')
def home():
    return render_template('index.html')


# ==========================================
# PÁGINA SOBRE
# ==========================================

@main_bp.route('/sobre')
def sobre():
    return render_template('sobre.html')


# ==========================================
# CADASTRO DE USUÁRIOS
# ==========================================

@main_bp.route('/cadastro', methods=['GET', 'POST'])
def cadastro():

    # Verifica se o usuário já está logado
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))

    if request.method == 'POST':

        # Recebe os dados do formulário
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        senha = request.form.get('senha', '')
        confirmar_senha = request.form.get('confirmar_senha', '')

        # Validação dos campos
        if not nome or not email or not senha or not confirmar_senha:
            flash('Por favor, preencha todos os campos.', 'error')
            return redirect(url_for('main.cadastro'))

        # Verifica se as senhas são iguais
        if senha != confirmar_senha:
            flash('As senhas não são iguais.', 'error')
            return redirect(url_for('main.cadastro'))

        # Verifica se o e-mail já está cadastrado
        usuario_existente = Usuario.query.filter_by(email=email).first()

        if usuario_existente:
            flash('Este e-mail já está cadastrado.', 'error')
            return redirect(url_for('main.cadastro'))

        # Criptografa a senha
        senha_hash = generate_password_hash(senha)

        # Cria um novo usuário
        novo_usuario = Usuario(
            nome=nome,
            email=email,
            senha=senha_hash
        )

        # Salva o usuário no banco de dados
        db.session.add(novo_usuario)
        db.session.commit()

        # Realiza o login automático
        login_user(novo_usuario)

        # Mensagem de sucesso
        flash(
            f'Conta criada com sucesso! Seja bem-vindo(a), {novo_usuario.nome}!',
            'success'
        )

        # Redireciona para a página inicial
        return redirect(url_for('main.home'))

    return render_template('cadastro.html')


# ==========================================
# LOGIN
# ==========================================

@main_bp.route('/login', methods=['GET', 'POST'])
def login():

    # Verifica se o usuário já está logado
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))

    if request.method == 'POST':

        # Recebe os dados do formulário
        email = request.form.get('email', '').strip()
        senha = request.form.get('senha', '')

        # Validação dos campos
        if not email or not senha:
            flash('Por favor, preencha todos os campos.', 'error')
            return redirect(url_for('main.login'))

        # Busca o usuário pelo e-mail
        usuario = Usuario.query.filter_by(email=email).first()

        # Verifica se o usuário existe
        if not usuario:
            flash('E-mail ou senha inválidos.', 'error')
            return redirect(url_for('main.login'))

        # Verifica se a senha está correta
        if not check_password_hash(usuario.senha, senha):
            flash('E-mail ou senha inválidos.', 'error')
            return redirect(url_for('main.login'))

        # Realiza o login
        login_user(usuario)

        # Mensagem de sucesso
        flash('Login realizado com sucesso!', 'success')

        # Redireciona para a página inicial
        return redirect(url_for('main.home'))

    return render_template('login.html')


# ==========================================
# ABERTURA DE CHAMADOS
# ==========================================

@main_bp.route('/suporte', methods=['GET', 'POST'])
@login_required
def suporte():

    if request.method == 'POST':

        # Recebe os dados do formulário
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        categoria = request.form.get('categoria', '')
        prioridade = request.form.get('prioridade', '')
        descricao = request.form.get('descricao', '').strip()

        # Validação dos campos
        if not nome or not email or not categoria or not prioridade or not descricao:
            flash(
                'Por favor, preencha todos os campos do formulário.',
                'error'
            )
            return redirect(url_for('main.suporte'))

        # Cria um novo chamado
        novo_chamado = Chamado(
            nome=nome,
            email=email,
            categoria=categoria,
            prioridade=prioridade,
            descricao=descricao,
            usuario_id=current_user.id
        )

        # Salva o chamado no banco de dados
        db.session.add(novo_chamado)
        db.session.commit()

        # Mensagem de sucesso
        flash(
            'Chamado enviado com sucesso! Nossa equipe de suporte entrará em contato.',
            'success'
        )

        # Redireciona para o formulário
        return redirect(url_for('main.suporte'))

    return render_template('suporte.html')


# ==========================================
# LOGOUT
# ==========================================

@main_bp.route('/logout', methods=['POST'])
@login_required
def logout():

    logout_user()

    flash('Você saiu da sua conta.', 'success')

    return redirect(url_for('main.home'))

# ==========================================
# MEUS CHAMADOS
# ==========================================

@main_bp.route('/meus-chamados')
@login_required
def meus_chamados():

    chamados = Chamado.query.filter_by(
        usuario_id=current_user.id
    ).order_by(Chamado.data_abertura.desc()).all()

    return render_template(
        'meus_chamados.html',
        chamados=chamados
    )


# ==========================================
# DETALHES DO CHAMADO
# ==========================================

@main_bp.route('/chamado/<int:chamado_id>')
@login_required
def detalhes_chamado(chamado_id):

    chamado = Chamado.query.get_or_404(chamado_id)

    # Verifica se o chamado pertence ao usuário logado
    if chamado.usuario_id != current_user.id and current_user.tipo != 'admin':
        flash(
            'Você não tem permissão para acessar este chamado.',
            'error'
        )
        return redirect(url_for('main.meus_chamados'))

    return render_template(
        'detalhes_chamado.html',
        chamado=chamado
    )


# ==========================================
# PAINEL ADMINISTRATIVO
# ==========================================

@main_bp.route('/admin')
@login_required
def painel_admin():

    # Verifica se o usuário é administrador
    if current_user.tipo != 'admin':
        flash('Acesso restrito aos administradores.', 'error')
        return redirect(url_for('main.home'))

    # Busca todos os chamados
    chamados = Chamado.query.order_by(
        Chamado.data_abertura.desc()
    ).all()

    return render_template(
        'admin.html',
        chamados=chamados
    )


# ==========================================
# ATUALIZAR STATUS DO CHAMADO
# ==========================================

@main_bp.route('/admin/atualizar-status/<int:chamado_id>', methods=['POST'])
@login_required
def atualizar_status(chamado_id):

    # Verifica se o usuário é administrador
    if current_user.tipo != 'admin':
        flash('Acesso restrito aos administradores.', 'error')
        return redirect(url_for('main.home'))

    # Busca o chamado
    chamado = Chamado.query.get_or_404(chamado_id)

    # Recebe o novo status enviado pelo formulário
    novo_status = request.form.get('status')

    # Status permitidos
    status_permitidos = [
        'Aberto',
        'Em andamento',
        'Concluído'
    ]

    # Valida o status
    if novo_status not in status_permitidos:
        flash('Status inválido.', 'error')
        return redirect(url_for('main.painel_admin'))

    # Atualiza o status
    chamado.status = novo_status

    # Salva no banco de dados
    db.session.commit()

    # Mensagem de sucesso
    flash(
        f'Chamado #{chamado.id} atualizado com sucesso!',
        'success'
    )

    return redirect(url_for('main.painel_admin'))


# ==========================================
# ATUALIZAR PRIORIDADE DO CHAMADO
# ==========================================

@main_bp.route('/atualizar_prioridade/<int:chamado_id>', methods=['POST'])
@login_required
def atualizar_prioridade(chamado_id):

    # Verifica se o usuário é administrador
    if current_user.tipo != 'admin':
        flash('Acesso restrito aos administradores.', 'error')
        return redirect(url_for('main.home'))

    # Busca o chamado
    chamado = Chamado.query.get_or_404(chamado_id)

    # Recebe a prioridade enviada pelo formulário
    nova_prioridade = request.form.get('prioridade')

    # Prioridades permitidas
    prioridades_validas = [
        'Baixa',
        'Média',
        'Alta'
    ]

    # Validação
    if nova_prioridade not in prioridades_validas:
        flash('Prioridade inválida.', 'error')
        return redirect(url_for('main.painel_admin'))

    # Atualiza a prioridade
    chamado.prioridade = nova_prioridade

    # Salva no banco de dados
    db.session.commit()

    # Mensagem de sucesso
    flash(
        f'Prioridade do chamado #{chamado.id} atualizada com sucesso!',
        'success'
    )

    return redirect(url_for('main.painel_admin'))
