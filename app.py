from flask import Flask, render_template, request, redirect, session


# Instancia a aplicação Flask
app = Flask(__name__, static_folder="css", static_url_path="/css")
# Define a chave secreta necessária para usar sessions
app.secret_key = "123" # necessário pra session


# Variável que armazena o usuário fixo (simples)
USER = "jamily"
# Variável que armazena a senha fixa (simples)
PASS = "123"




# Rota de login que aceita requisições GET e POST
@app.route("/", methods=["GET", "POST"])
def login():
    # Verifica se o método da requisição é POST
    if request.method == "POST":
        # Captura o nome de usuário do formulário
        username = request.form["username"]
        # Captura a senha do formulário
        password = request.form["password"]


        # Valida se as credenciais estão corretas
        if username == USER and password == PASS:
            # Armazena o usuário na sessão se as credenciais forem válidas
            session["user"] = username
            # Redireciona para a página de boas-vindas
            return redirect("/welcome")
        else:
            # Retorna mensagem de erro se as credenciais forem inválidas
            return "Login errado "


    # Renderiza o template de login para requisições GET
    return render_template("login.html")




# Rota da página de boas-vindas
@app.route("/welcome")
def welcome():
    # Verifica se o usuário está autenticado (tem sessão ativa)
    if "user" in session:
        # Renderiza a página de boas-vindas passando o usuário da sessão
        return render_template("welcome.html", user=session["user"])
    # Redireciona para a página de login se não estiver autenticado
    return redirect("/")




# Rota para fazer logout
@app.route("/logout")
def logout():
    # Limpa todos os dados da sessão
    session.clear()
    # Redireciona para a página de login
    return redirect("/")




# Inicia a aplicação Flask em modo debug
app.run(debug=True)
