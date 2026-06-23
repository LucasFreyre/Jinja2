from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Nosso banco de dados temporário em memória
livros = [
    {"id": 1, "titulo": "O Senhor dos Anéis", "autor": "J.R.R. Tolkien", "ano": 1954},
    {"id": 2, "titulo": "1984", "autor": "George Orwell", "ano": 1949},
]
proximo_id = 3

# 1. ROTA DE LISTAGEM
@app.route('/')
@app.route('/biblioteca')
def biblioteca():
    return render_template('biblioteca.html', livros=livros)

# 2. ROTA DE INSERÇÃO (Recebe os dados do criar_livro.html)
@app.route('/livro/novo', methods=['GET', 'POST'])
def criar_livro():
    global proximo_id
    if request.method == 'POST':
        # Captura o que o usuário digitou nos inputs do formulário
        titulo = request.form.get('titulo')
        autor = request.form.get('autor')
        ano = request.form.get('ano')
        
        # Cria o novo dicionário e adiciona à nossa lista
        novo_item = {"id": proximo_id, "titulo": titulo, "autor": autor, "ano": ano}
        livros.append(novo_item)
        proximo_id += 1
        
        # Redireciona de volta para a página inicial
        return redirect(url_for('biblioteca'))
        
    return render_template('criar_livro.html')

# 3. ROTA DE EDIÇÃO (Recebe os dados do editar_livro.html)
@app.route('/livro/editar/<int:id>', methods=['GET', 'POST'])
def editar_livro(id):
    # Procura o livro pelo ID que veio na URL
    livro = next((l for l in livros if l['id'] == id), None)
    if not livro:
        return "Livro não encontrado", 404
        
    if request.method == 'POST':
        # Atualiza os dados do livro encontrado com as novas informações
        livro['titulo'] = request.form.get('titulo')
        livro['autor'] = request.form.get('autor')
        livro['ano'] = request.form.get('ano')
        return redirect(url_for('biblioteca'))
        
    return render_template('editar_livro.html', livro=livro)

# 4. ROTA DE DELEÇÃO (Ativada pelo formulário de deletar na listagem)
@app.route('/livro/deletar/<int:id>', methods=['POST'])
def deletar_livro(id):
    global livros
    # Recria a lista de livros deixando de fora o livro com o ID selecionado
    livros = [l for l in livros if l['id'] != id]
    return redirect(url_for('biblioteca'))

if __name__ == '__main__':
    app.run(debug=True)