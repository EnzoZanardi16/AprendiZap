import cherrypy


class PaginaCie():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Ciências</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>


<main>
    <section class="hero">
        <h1>Introdução de Ciências</h1>
        <p>Conheça os principais conceitos utilizados em Ciências.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Matéria</h3>
            <p>Tudo aquilo que possui massa e ocupa espaço, podendo ser encontrada em diferentes estados físicos.</p>

            <h3>Energia</h3>
            <p>Capacidade de provocar mudanças e transformações, podendo aparecer de diferentes formas na natureza.</p>

            <h3>Meio ambiente</h3>
            <p>Estudo dos elementos naturais e das relações entre os seres vivos e o ambiente onde vivem.</p>

            <h3>Corpo humano</h3>
            <p>Conhecimento sobre os principais órgãos, sistemas e funções responsáveis pelo funcionamento do organismo.</p>

            <h3>Sistema Solar</h3>
            <p>Estudo do Sol, dos planetas e de outros corpos celestes que fazem parte do nosso sistema.</p>

            <h3>Água e ar</h3>
            <p>Estudo da importância da água e do ar para a vida e de suas características e propriedades.</p>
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
