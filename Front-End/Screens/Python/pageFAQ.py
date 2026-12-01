import cherrypy

class PaginaFAQ():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''
        <!DOCTYPE html>
<html lang="pt-br">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | FAQ</title>
    <link rel="stylesheet" href="../Styles/style.css">
    <link rel="stylesheet" href="../Styles/FAQ.css">
</head>

<body>


    <div id="faq">

        <h1>DÚVIDAS FREQUENTES</h1>

        <p>
            Sabemos que dúvidas são comuns. Tire todas aqui.
        </p>

    </div>

    <div class="caixa-faq">

        <details>

            <summary>
                O que é o AprendiZap?
            </summary>

            <p>
                O AprendiZap é uma plataforma criada para conectar
                estudantes que precisam de reforço escolar com
                professores voluntários dispostos a compartilhar
                seus conhecimentos.
            </p>

        </details>

        <details>

            <summary>
                Como posso solicitar uma aula de reforço?
            </summary>

            <p>
                Para solicitar reforço, acesse a opção "Reforço"
                no menu, preencha os dados solicitados e informe
                a disciplina e o conteúdo em que precisa de ajuda.
            </p>

        </details>

        <details>

            <summary>
                As aulas são gratuitas?
            </summary>

            <p>
                A proposta do AprendiZap é conectar estudantes
                com professores voluntários. As condições do
                atendimento são apresentadas no momento da
                solicitação.
            </p>

        </details>

        <details>

    <summary>
        Quem pode se cadastrar como professor voluntário?
    </summary>

    <p>
        Professores, estudantes universitários e profissionais da área
        da educação podem se cadastrar para compartilhar seus conhecimentos
        e ajudar alunos que precisam de reforço.
    </p>

</details>

<details>

    <summary>
        Quais disciplinas estão disponíveis para reforço?
    </summary>

    <p>
        A plataforma disponibiliza diferentes disciplinas para reforço,
        como Matemática, Português, Física e Ciências, de acordo com os
        professores voluntários cadastrados.
    </p>

</details>

        <div class="duvida">

            <form>

                <h2>Não encontrou o que precisa?</h2>

                <p>
                    Deixe um comentário e responderemos suas perguntas!
                </p>

                <textarea
                    id="fcom"
                    name="fcom"
                    rows="10">
                </textarea>

                <div class="botoes">

                    <input
                        type="submit"
                        id="bgravar"
                        value="Gravar"
                    >

                    <input
                        type="reset"
                        id="blimpar"
                        value="Limpar"
                    >

                </div>

            </form>

        </div>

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

            <a href="disciplinas.html">Nossas disciplinas</a>
            <a href="professores.html">Nossos professores</a>
            <a href="solicitar.html">Solicitar reforço</a>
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

        return html 