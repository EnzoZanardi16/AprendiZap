import cherrypy


class PaginaMat():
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
    <title>AprendiZap | Matemática</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>
<main>
    <section class="hero">
        <h1>Introdução a matemática</h1>
        <p>Conheça os principais conceitos utilizados na matemática.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Operações básicas</h3>
            <p>Adição, subtração, multiplicação e divisão, utilizadas na resolução de diferentes tipos de cálculos.</p>

            <h3>Frações e números decimais</h3>
            <p>Representação de partes de um todo e utilização de números decimais em cálculos e situações do cotidiano.</p>

            <h3>Porcentagem</h3>
            <p>Forma de representar uma parte de um valor em relação a 100, muito utilizada em descontos, aumentos e comparações.</p>

            <h3>Equações</h3>
            <p>Expressões matemáticas que possuem uma incógnita e precisam ser resolvidas para encontrar um determinado valor.</p>

            <h3>Raiz e Proporção</h3>
            <p>Relações entre diferentes valores utilizadas para comparar quantidades e resolver problemas.</p>

            <h3>Geometria</h3>
            <p>Estudo das formas, medidas, ângulos, perímetros e áreas de diferentes figuras geométricas.</p>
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
