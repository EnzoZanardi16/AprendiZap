import cherrypy


class PaginaHis():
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
    <title>AprendiZap | História</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>

<main>
    <section class="hero">
        <h1>Introdução a História</h1>
        <p>Conheça os principais conteudos do primeiro bimestre de História.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Antiguidade</h3>
            <p>Estudo das primeiras grandes civilizações, como Egito, Grécia e Roma, e suas principais características.</p>

            <h3>Idade Média</h3>
            <p>Período marcado pelo feudalismo, pela influência da Igreja e pelas transformações políticas e sociais na Europa.</p>

            <h3>Grandes Navegaçõeses</h3>
            <p>Expansão marítima realizada principalmente por países europeus em busca de novas rotas comerciais e territórios.</p>

            <h3>Brasil Colonial</h3>
            <p>Período em que o Brasil esteve sob domínio português, envolvendo economia, escravidão, sociedade e exploração do território.</p>

            <h3>Revolução industrial</h3>
            <p>Processo de transformação da produção causado pelo desenvolvimento das máquinas e das fábricas.</p>

            <h3>Independência do Brasil</h3>
            <p>Processo que levou o Brasil a deixar de ser uma colônia portuguesa e se tornar um país independente.</p>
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
