import cherrypy


class PaginaFis():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Física</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>


<main>
    <section class="hero">
        <h1>Introdução a Fisíca</h1>
        <p>Conheça os principais conceitos utilizados na Física.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Movimento</h3>
            <p>Estudo da mudança de posição de um corpo em relação a um determinado ponto de referência.</p>

            <h3>Velocidade</h3>
            <p>Grandeza utilizada para determinar a rapidez com que um corpo muda sua posição durante determinado período.</p>

            <h3>Aceleração</h3>
            <p>Variação da velocidade de um corpo ao longo do tempo.</p>

            <h3>Força</h3>
            <p>Ação capaz de alterar o movimento de um corpo ou provocar mudanças em sua forma.</p>

            <h3>Energia</h3>
            <p>Capacidade de realizar trabalho ou provocar transformações em um sistema.</p>

            <h3>Leis de Newton</h3>
            <p>Conjunto de leis que explicam a relação entre força, movimento e comportamento dos corpos.</p>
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
