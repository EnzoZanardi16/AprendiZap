import cherrypy


class PaginaPortfolio():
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
    <title>AprendiZap | Portfólio</title>
    <link rel="stylesheet" href="/Styles/cont.css">
    <link rel="stylesheet" href="/Styles/style.css">
</head>
<body>
<main>
    <section class="hero">
        <h1>Portfólio dos Integrantes</h1>
        <p>Conheça os integrantes responsáveis pelo desenvolvimento do projeto.</p>
    </section>
    <section class="container">
        <div class="portfolio">
            <article class="profile">
                <div class="avatar">A</div>
                <div>
                    <h3>Adriano Yuuki Fucushima</h3>
                    <div class="role">Design e Desenvolvimento</div>
                    <p>Responsável pela criação do design e identidade visual do projeto, utilizando o Figma para planejar e organizar a estrutura das páginas. Também participou da documentação e colaborou ativamente no desenvolvimento do código do site, contribuindo com ideias, ajustes e melhorias em praticamente todas as etapas do projeto.</p>
                    <div class="tags">
                        <span class="tag">DESIGN</span>
                        <span class="tag">FIGMA</span>
                        <span class="tag">DESENVOLVIMENTO</span>
                        <span class="tag">DOCUMENTAÇÃO</span>
                        <span class="tag">CSS</span>
                        <span class="tag">HTML</span>
                        <span class="tag">WEB</span>
                    <a class="button" href="/rotaadriano/">Portfólio</a>
                    </div>
                </div>
            </article>
            <article class="profile">
                <div class="avatar">E</div>
                <div>
                    <h3>Enzo Silva Zanardi</h3>
                    <div class="role">Desenvolvimento Web e Documentação</div>
                    <p>Responsável pelo desenvolvimento e organização das páginas do site, utilizando HTML e CSS para estruturar e estilizar os conteúdos. Também realizou a documentação das páginas desenvolvidas.</p>
                    <div class="tags">
                        <span class="tag">DOCUMENTAÇÃO</span>
                        <span class="tag">CSS</span>
                        <span class="tag">HTML</span>
                        <span class="tag">WEB</span>
                    <a class="button" href="/rotaenzo/">Portfólio</a>
                    </div>
                </div>
            </article>
            <article class="profile">
                <div class="avatar">GB</div>
                <div>
                    <h3>Gabriel de Brito Colombo</h3>
                    <div class="role">Desenvolvimento Web e Documentação</div>
                    <p>Responsável pela criação e organização das páginas do projeto, utilizando HTML e CSS para desenvolver uma estrutura funcional, organizada e visualmente agradável. Participa da documentação do projeto.</p>
                    <div class="tags">
                        <span class="tag">DOCUMENTAÇÃO</span>
                        <span class="tag">CSS</span>
                        <span class="tag">HTML</span>
                        <span class="tag">WEB</span>
                    <a class="button" href="/rotabiel/">Portfólio</a>
                    </div>
                </div>
            </article>
            <article class="profile">
                <div class="avatar">GE</div>
                <div>
                    <h3>Gabriel Esquiçato Santos</h3>
                    <div class="role">Desenvolvimento Web e Documentação</div>
                    <p>Responsável pelo desenvolvimento e organização das páginas do site, utilizando HTML e CSS para estruturar e estilizar os conteúdos. Também realizou a documentação das páginas desenvolvidas.</p>
                    <div class="tags">
                        <span class="tag">DOCUMENTAÇÃO</span>
                        <span class="tag">CSS</span>
                        <span class="tag">HTML</span>
                        <span class="tag">WEB</span>
                    <a class="button" href="/rotabibis/">Portfólio</a>
                    </div>
                </div>
            </article>
            <article class="profile">
                <div class="avatar">GL</div>
                <div>
                    <h3>Guilherme Leonardo Popi Pacheco</h3>
                    <div class="role">Desenvolvimento Web e Documentação</div>
                    <p>Responsável pelo desenvolvimento das páginas e organização dos conteúdos utilizando HTML e CSS, contribuindo para a estrutura e apresentação do site. Participa da documentação do projeto.</p>
                    <div class="tags">
                        <span class="tag">DOCUMENTAÇÃO</span>
                        <span class="tag">CSS</span>
                        <span class="tag">HTML</span>
                        <span class="tag">WEB</span>
                    <a class="button" href="/rotagui/">Portfólio</a>
                    </div>
                </div>
            </article>
            <article class="profile">
                <div class="avatar">K</div>
                <div>
                    <h3>Kevyn de Souza Rodrigues</h3>
                    <div class="role">Desenvolvimento Web e Documentação</div>
                    <p>Responsável pela construção e organização das páginas do projeto, trabalhando com HTML e CSS para criar uma experiência simples, organizada e funcional. Participa da documentação do projet</p>
                    <div class="tags">
                        <span class="tag">DOCUMENTAÇÃO</span>
                        <span class="tag">CSS</span>
                        <span class="tag">HTML</span>
                        <span class="tag">WEB</span>
                    <a class="button" href="/rotakevyn/">Portfólio</a>
                    </div>
                </div>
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
