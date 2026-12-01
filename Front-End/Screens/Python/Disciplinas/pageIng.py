import cherrypy


class PaginaIng():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''
    <!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Inglês</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>
<main>
    <section class="hero">
        <h1>Introdução a língua Inglesa</h1>
        <p>Conheça os principais conceitos utilizados na língua Inglesa</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Verb to be</h3>
            <p>Verbo utilizado principalmente para indicar estados, características, identidade e localização de pessoas ou objetos.</p>

            <h3>Pronomes pessoais</h3>
            <p>Palavras utilizadas para representar pessoas ou coisas, como I, you, he, she, it, we e they.</p>

            <h3>Simple Present</h3>
            <p>Tempo verbal utilizado para falar sobre hábitos, rotinas, fatos e situações que acontecem com frequência.</p>

            <h3>Vocabulário</h3>
            <p>Aprendizado de palavras e expressões utilizadas em situações comuns de comunicação em inglês.</p>

            <h3>Números e cores</h3>
            <p>Aprendizado dos números e das principais cores utilizadas na língua inglesa.</p>

            <h3>Interpretação de textos</h3>
            <p>Leitura e compreensão de textos em inglês, identificando informações e o significado de palavras e frases.</p>
            <a class="button" href="/rotaconteudos/">VOLTAR</a>
        </article>
    </section>
</main>
<footer class="rodape">
    <div class="rodape-conteudo">
        <div class="rodape-apresentacao">
            <img src="../../Assets/Logo-principal.png" alt="Logo AprendiZap">
            <p>Conhecimento que conecta. Pessoas que transformam. Uma comunidade para aprender e compartilhar.</p>
        </div>
        <div class="rodape-coluna">
            <h2>Institucional</h2>
            <a href="/rotaprincipal/">Conheça o projeto</a>
            <a href="/rotafaq/">Perguntas frequentes</a>
            <a href="/rotavoluntario/">Como participar</a>
        </div>
        <div class="rodape-coluna">
            <h2>Aprenda</h2>
            <a href="/rotaconteudos/">Nossas disciplinas</a>
            <a href="/rotaprofessores/">Nossos professores</a>
            <a href="/rotasolitacao/">Solicitar reforço</a>
            <a href="/rotablog/">Blog e artigos</a>
        </div>
        <div class="rodape-coluna">
            <h2>Informações</h2>
            <p>Os formulários são demonstrativos. Os dados digitados não são enviados nem armazenados pelo projeto.</p>
            <p>Projeto acadêmico demonstrativo. Perfis, vagas, indicadores e depoimentos são ilustrativos.</p>
        </div>
    </div>
    <div class="rodape-final">AprendiZap · Projeto acadêmico demonstrativo · Aprender é melhor quando é para todos.</div>
</footer>
<script src="https://kit.fontawesome.com/08621cdf64.js" crossorigin="anonymous"></script>
</body>
</html>
'''

        return html
