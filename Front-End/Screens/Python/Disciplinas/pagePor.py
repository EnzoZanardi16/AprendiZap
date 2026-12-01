import cherrypy


class PaginaPor():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>AprendiZap | Português</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>



<main>
    <section class="hero">
        <h1>Introdução a língua Portuguesa</h1>
        <p>Conheça os principais conceitos utilizados na língua Portuguesa.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Interpretação de texto</h3>
            <p>Compreensão das informações apresentadas em um texto, identificando ideias principais, opiniões e informações importantes.</p>

            <h3>Classes gramaticais</h3>
            <p>Estudo das diferentes categorias das palavras, como substantivos, adjetivos, verbos, pronomes e advérbios.</p>

            <h3>Substantivos e adjetivos</h3>
            <p>Identificação de palavras que nomeiam seres, objetos e lugares e de palavras que caracterizam essas coisas.</p>

            <h3>Verbos</h3>
            <p>Estudo das palavras que indicam ações, estados ou acontecimentos e suas variações de tempo e pessoa.</p>

            <h3>Pontuação</h3>
            <p>Utilização correta de sinais como ponto, vírgula, ponto de interrogação e exclamação para organizar os textos.</p>

            <h3>Produção de texto</h3>
            <p>Desenvolvimento da escrita, organização das ideias e construção de textos claros e coerentes.</p>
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
