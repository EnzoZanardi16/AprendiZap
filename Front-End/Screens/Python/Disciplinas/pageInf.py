import cherrypy


class PaginaInf():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Informática</title>
    <link rel="stylesheet" href="../../Styles/cont.css">
    <link rel="stylesheet" href="../../Styles/style.css">
</head>
<body>
<main>
    <section class="hero">
        <h1>Introdução a Informática</h1>
        <p>Conheça os principais conceitos utilizados na Informática.</p>
    </section>

    <section class="container">
        <article class="card">
            <h3>Hardware e Software</h3>
            <p>Hardware corresponde às partes físicas do computador, enquanto software são os programas e sistemas utilizados.</p>

            <h3>Sistemas Operacionai</h3>
            <p>Programas responsáveis por controlar o funcionamento do computador e permitir a utilização de outros aplicativos.</p>

            <h3>Internet</h3>
            <p>Rede mundial que permite a comunicação e o compartilhamento de informações entre computadores e outros dispositivos.</p>

            <h3>Segurança Digital</h3>
            <p>Práticas utilizadas para proteger informações, contas e dispositivos contra golpes, vírus e acessos não autorizados</p>

            <h3>HTML</h3>
            <p>Linguagem utilizada para estruturar o conteúdo de páginas da internet, como textos, imagens, links e títulos.</p>

            <h3>CSS</h3>
            <p>Linguagem utilizada para definir a aparência das páginas, trabalhando com cores, fontes, tamanhos e posicionamento.</p>

            <h3>Algoritmos</h3>
            <p>Sequência de passos organizados para resolver um problema ou realizar determinada tarefa.</p>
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
