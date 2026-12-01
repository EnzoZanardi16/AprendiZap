import cherrypy


class PaginaGeo():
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
    <title>AprendiZap | Geografia</title>
   <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>

<main>
    <section class="hero">
        <h1>Introdução a Geográfia</h1>
        <p>Conheça os principais conceitos utilizados na Geográfia.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Cartografia</h3>
            <p>Estudo dos mapas e das diferentes formas utilizadas para representar o espaço geográfico.</p>

            <h3>Relevo</h3>
            <p>Estudo das diferentes formas da superfície terrestre, como montanhas, planaltos, planícies e depressões.</p>

            <h3>Clima</h3>
            <p>Análise das condições atmosféricas de uma região durante longos períodos de tempo.</p>

            <h3>Vegetação</h3>
            <p>Estudo dos diferentes tipos de plantas encontrados nas regiões do planeta e sua relação com o clima e o solo.</p>

            <h3>População</h3>
            <p>Estudo das características, distribuição e crescimento da população em diferentes regiões.</p>

            <h3>Urbanização</h3>
            <p>Processo de crescimento das cidades e aumento da população que vive em áreas urbanas.</p>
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
