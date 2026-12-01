import cherrypy


class PaginaConteudos():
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
    <title>AprendiZap | Conteúdos</title>
    <link rel="stylesheet" href="/Styles/cont.css">
    <link rel="stylesheet" href="/Styles/style.css">
</head>
<body>
<main>
    <section class="hero">
        <h1>Conteúdos do Primeiro Bimestre</h1>
        <p>Materiais e conteúdos estudados durante o primeiro bimestre.</p>
    </section>
    <section class="container">
        <h2 class="section-title">Páginas e conteúdos</h2>
        <div class="cards">
            <article class="card">
                <h3>MATEMÁTICA</h3>
                <p>Estudo dos números, cálculos, formas, medidas e relações matemáticas utilizadas para resolver problemas.</p>
                <a class="button" href="/rotamat/">VER CONTEÚDO</a>
            </article>
            <article class="card">
                <h3>PORTUGUÊS</h3>
                <p>Estudo da língua portuguesa, envolvendo leitura, interpretação, escrita e conhecimentos de gramática utilizados na comunicação.</p>
                <a class="button" href="/rotapor/">VER CONTEÚDO</a>
            </article>
            <article class="card">
                <h3>HISTÓRIA</h3>
                <p>Estudo dos acontecimentos, povos e sociedades do passado, buscando compreender as mudanças que aconteceram ao longo do tempo.</p>
                <a class="button" href="/rotahis/">VER CONTEÚDO</a>
            </article>
            <article class="card">
                <h3>GEOGRÁFIA</h3>
                <p>Estudo do espaço geográfico, analisando a natureza, o clima, a população e a relação entre as pessoas e o ambiente.</p>
                <a class="button" href="/rotageo/">VER CONTEÚDO</a>
            </article>
            <article class="card">
                <h3>INFORMÁTICA</h3>
                <p>Estudo dos computadores, programas e tecnologias utilizadas para criar, organizar, armazenar e compartilhar informações.</p>
                <a class="button" href="/rotainf/">VER CONTEÚDO</a>
            </article>
            <article class="card">
                <h3>BIOLOGIA</h3>
                <p>Ciência que estuda os seres vivos, suas características, seu funcionamento e as relações que possuem com o ambiente.</p>
                <a class="button" href="/rotabio/">VER CONTEÚDOS</a>
            </article>
            <article class="card">
                <h3>FÍSICA</h3>
                <p>Ciência que estuda os fenômenos da natureza relacionados à matéria, energia, movimento, força e suas diferentes transformações.</p>
                <a class="button" href="/rotafis/">VER CONTEÚDOS</a>
            </article>
            <article class="card">
                <h3>CIÊNCIAS</h3>
                <p>Área que estuda os fenômenos naturais, os seres vivos, o corpo humano, o planeta e as relações entre o ambiente e a sociedade.</p>
                <a class="button" href="/rotacie/">VER CONTEÚDOS</a>
            </article>
            <article class="card">
                <h3>QUÍMICA</h3>
                <p>Ciência que estuda a matéria, sua composição, propriedades e as transformações que acontecem por meio de diferentes processos.</p>
                <a class="button" href="/rotaqui/">VER CONTEÚDOS</a>
            </article>
            <article class="card">
                <h3>INGLÊS</h3>
                <p>Estudo da língua inglesa, desenvolvendo conhecimentos de leitura, escrita, compreensão e comunicação em diferentes situações.</p>
                <a class="button" href="/rotaing/">VER CONTEÚDOS</a>
            </article>
        </div>
    </section>
</main>
<footer class="rodape">
    <div class="rodape-conteudo">

        <div class="rodape-apresentacao">
            <img src="/Assets/Logo-principal.png" alt="Logo AprendiZap">

            <p>
                Conhecimento que conecta. Pessoas que transformam.
                Uma comunidade para aprender e compartilhar.
            </p>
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
            <a href="/rotasolicitacao/">Solicitar reforço</a>
            <a href="/rotablog/">Blog e artigos</a>
        </div>

        <div class="rodape-coluna">
            <h2>Informações</h2>

            <p>
                Os formulários são demonstrativos. Os dados digitados
                não são enviados nem armazenados pelo projeto.
            </p>

            <p>
                Projeto acadêmico demonstrativo. Perfis, vagas,
                indicadores e depoimentos são ilustrativos.
            </p>
        </div>

    </div>

    <div class="rodape-final">
        AprendiZap · Projeto acadêmico demonstrativo ·
        Aprender é melhor quando é para todos.
    </div>
</footer>
<script src="https://kit.fontawesome.com/08621cdf64.js" crossorigin="anonymous"></script>
</body>
</html>
'''

        return html
