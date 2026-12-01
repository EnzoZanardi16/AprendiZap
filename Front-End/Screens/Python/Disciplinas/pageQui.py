import cherrypy


class PaginaQui():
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
    <title>AprendiZap | Química</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>

<main>
    <section class="hero">
        <h1>Introdução a Química</h1>
        <p>Conheça os principais conceitos utilizados na Química.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Matéria</h3>
            <p>Estudo de tudo aquilo que possui massa e ocupa espaço, analisando suas características e propriedades.</p>

            <h3>Átomos</h3>
            <p>Unidades muito pequenas que formam a matéria e são constituídas por partículas como prótons, nêutrons e elétrons.</p>

            <h3>Elementos químicos</h3>
            <p>Substâncias formadas por átomos que possuem o mesmo número de prótons em seus núcleos.</p>

            <h3>Tabela Periódica</h3>
            <p>Organização dos elementos químicos de acordo com suas propriedades e características</p>

            <h3>Substâncias e misturas</h3>
            <p>Estudo das diferenças entre materiais formados por um único componente e aqueles formados por diferentes componentes.</p>

            <h3>Reações químicas</h3>
            <p>Transformações em que determinadas substâncias são modificadas e dão origem a novas substâncias.</p>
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
