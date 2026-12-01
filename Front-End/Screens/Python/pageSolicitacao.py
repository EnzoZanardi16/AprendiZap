import cherrypy
import sqlite3
import random
BANCO = "../../../Back-End/AprendiZap.db"

def gerar_usuario_id(cursor):

    while True:

        usuario_id = random.randint(0, 999)

        cursor.execute(
            "SELECT id FROM solicitacoes WHERE usuario_id = ?",
            (usuario_id,)
        )

        if cursor.fetchone() is None:
            return usuario_id


class PaginaSolicitacoes():

    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self, nome=None, email=None, disciplina=None,
              conteudo=None, data=None, horario=None, descricao=None):

        html = self.topo
        html += '''<!DOCTYPE html>
<html lang="pt-br">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Solicitação de Reforço</title>
    <link rel="stylesheet" href="/Styles/style.css">
    <link rel="stylesheet" href="/Styles/FAQ.css">
</head>

<body>



    <div id="titulo-reforco">

        <h1>Solicitação de Reforço</h1>

        <p>
            Preencha as informações abaixo para solicitar uma aula de reforço.
        </p>

    </div>

    <div class="caixa-reforco">

        <form method="POST" action="">

            <div class="linha-formulario">

                <div class="campo-reforco">

                    <label for="nome">
                        <strong>Nome completo</strong>
                    </label>

                    <input
                        type="text"
                        id="nome"
                        name="nome"
                    >

                </div>

                <div class="campo-reforco">

                    <label for="email">
                        <strong>E-mail</strong>
                    </label>

                    <input
                        type="email"
                        id="email"
                        name="email"
                    >

                </div>

            </div>

            <div class="linha-formulario">

                <div class="campo-reforco">

                    <label for="disciplina">
                        <strong>Disciplina</strong>
                    </label>

                    <select id="disciplina" name="disciplina">

                        <option>Selecione uma disciplina</option>
                        <option>Matemática</option>
                        <option>Português</option>
                        <option>Física</option>
                        <option>Ciências</option>

                    </select>

                </div>


            </div>

            <div class="campo-reforco campo-inteiro">

                <label for="conteudo">
                    <strong>Conteúdo que precisa de ajuda</strong>
                </label>

                <input
                    type="text"
                    id="conteudo"
                    name="conteudo"
                >

            </div>

            <div class="linha-formulario">

                <div class="campo-reforco">

                    <label for="data">
                        <strong>Data desejada</strong>
                    </label>

                    <input
                        type="date"
                        id="data"
                        name="data"
                    >

                </div>

                <div class="campo-reforco">

                    <label for="horario">
                        <strong>Horário desejado</strong>
                    </label>

                    <input
                        type="time"
                        id="horario"
                        name="horario"
                    >

                </div>

            </div>

            <div class="campo-reforco campo-inteiro">

                <label for="descricao">
                    <strong>Conte um pouco sobre sua dificuldade</strong>
                </label>

                <textarea
                    id="descricao" name="descricao" rows="7">
                </textarea>

            </div>

            <div class="botoes-reforco">

                <input
                    type="submit"
                    id="benviar-reforco"
                    value="Solicitar Reforço"
                >

                <input
                    type="reset"
                    id="blimpar-reforco"
                    value="Limpar"
                >

            </div>

        </form>

    </div>

     <footer class="rodape">
    <div class="rodape-conteudo">

        <div class="rodape-apresentacao">
            <img src="../Assets/Logo-principal.png" alt="Logo AprendiZap">

            <p>
                Conhecimento que conecta. Pessoas que transformam.
                Uma comunidade para aprender e compartilhar.
            </p>
        </div>

        <div class="rodape-coluna">
            <h2>Institucional</h2>

            <a href="index.html#sobre">Conheça o projeto</a>
            <a href="index.html#faq">Perguntas frequentes</a>
            <a href="voluntario.html">Como participar</a>
        </div>

        <div class="rodape-coluna">
            <h2>Aprenda</h2>

            <a href="conteudos.html">Nossas disciplinas</a>
            <a href="main_Professores.html">Nossos professores</a>
            <a href="reforço.html">Solicitar reforço</a>
            <a href="blog.html">Blog e artigos</a>
        </div>

        <div class="rodape-coluna">
            <h2>Informações</h2>

            <p>
                Os formulários são demonstrativos. Os dados digitados
                não são enviados nem armazenados pelo projeto.
            </p>

            <p>
                Projeto acadêmico demonstrativo. Perfis, vagas,
                indicadores e depoimentos são ilustrativos.
            </p>
        </div>

    </div>

    <div class="rodape-final">
        AprendiZap · Projeto acadêmico demonstrativo ·
        Aprender é melhor quando é para todos.
    </div>
</footer>

    <script
        src="https://kit.fontawesome.com/08621cdf64.js"
        crossorigin="anonymous">
    </script>

</body>

</html>'''
        if cherrypy.request.method == "POST":

            
            conexao = sqlite3.connect(BANCO)
            cursor = conexao.cursor()

         
            usuario_id = gerar_usuario_id(cursor)

            
            cursor.execute("""
                INSERT INTO solicitacoes (
                    sol_nome,
                    sol_email,
                    sol_disciplina,
                    sol_conteudo,
                    sol_data,
                    sol_horario,
                    sol_detalhes,
                    usuario_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                nome,
                email,
                disciplina,
                conteudo,
                data,
                horario,
                descricao, usuario_id
            ))

            conexao.commit()

            
            conexao.close()

            
            html = html.replace(
                "</body>",
                "<p>Solicitação enviada com sucesso!</p></body>"
            )

        return html