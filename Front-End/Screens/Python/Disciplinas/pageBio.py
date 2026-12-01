import cherrypy


class PaginaBio():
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
    <title>AprendiZap | Biologia</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>

<main>
    <section class="hero">
        <h1>Introdução a biologia</h1>
        <p>Conheça os principais conceitos utilizados na biologia.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Células</h3>
            <p>Unidades básicas que formam os seres vivos e realizam funções essenciais para o funcionamento do organismo.</p>

            <h3>Seres vivos</h3>
            <p>Estudo das características que diferenciam os seres vivos, como crescimento, reprodução, alimentação e metabolismo.</p>

            <h3>Genética</h3>
            <p>Área que estuda a hereditariedade e a transmissão de características dos pais para os descendentes.</p>

            <h3>Ecologia</h3>
            <p>Estudo das relações entre os seres vivos e o ambiente em que vivem.</p>

            <h3>Cadeias alimentares</h3>
            <p>Representação das relações de alimentação entre os organismos dentro de um determinado ambiente.</p>

            <h3>Corpo humano</h3>
            <p>Estudo dos principais órgãos e sistemas responsáveis pelo funcionamento do corpo.</p>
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
