import cherrypy


class PaginaGui():

    @cherrypy.expose()
    def index(self):
        html = '''<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Meu Portfólio Pessoal</title>
    <link rel="stylesheet" href="/Portifolios/portfolio-guilherme/gui.css">
</head>
<body>

    <header>
        <h1>Guilherme</h1>
        <p>Estudante de Tecnologia / Desenvolvedor</p>

        <img src="/Portifolios/portfolio-guilherme/praia.jpeg" alt="Foto de perfil" width="200">

        <nav>
            <a href="#projetos">Projetos</a> | 
            <a href="#meu-hobby">Hobby</a>
        </nav>
    </header>

    <section>
        <h2>Escolaridade e Cursos</h2>
        
        <table>
            <thead>
                <tr>
                    <th>Curso / Ensino</th>
                    <th>Instituição</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Ensino Médio</td>
                    <td>Colégio Êxito (Sistema Anglo)</td>
                    <td>Concluído</td>
                </tr>
                <tr>
                    <td>Bacharelado Sistemas de Informação</td>
                    <td>UNOESTE</td>
                    <td>Cursando</td>
                </tr>

                <tr>
                    <td>Oficina: Inteligência Emocional e Convivência</td>
                    <td>Sebrae</td>
                    <td>Concluído</td>
                </tr>
                
            </tbody>
        </table>

        <h3>Principais Aprendizados:</h3>
        <ul>
            <li>Lógica de programação</li>
            <li>Estruturação de páginas web com HTML5</li>
            <li>Estilização de layouts com CSS3</li>
        </ul>
    </section>

<section id="tecnologias">
    <h2>Linguagens e Tecnologias</h2>
    
    <div class="cards-container">
        <div class="card-tech">
            <img src="/Portifolios/portfolio-guilherme/htmlcss.png" alt="Logo HTML5 e CSS3" width="60">
            <h3>HTML5 & CSS3</h3>
            <p>Desenvolvimento e estilização de páginas web estruturadas e responsivas.</p>
        </div>

        <div class="card-tech">
            <img src="/Portifolios/portfolio-guilherme/c.png" alt="Logo Linguagem C" width="60">
            <h3>Linguagem C</h3>
            <p>Base de lógica de programação aprendida na faculdade.</p>
        </div>

        <div class="card-tech">
            <img src="/Portifolios/portfolio-guilherme/python.png" alt="Logo Python" width="60">
            <h3>Python</h3>
            <p>Desenvolvimento de rotinas e resolução de problemas.</p>
        </div>
    </div>
</section>

    <section id="projetos">
        <h2>Meus Projetos</h2>

        <div>
            <h3>1. Otimização de Conteúdo para SEO</h3>
            <p>Desenvolvimento de uma página focada em boas práticas de SEO, com hierarquia de títulos e marcação de palavras-chave.</p>
            <p>
                <a href="https://guilhermepch.github.io/Otimiza-o-de-Conte-do-para-SEO/" target="_blank">
                    🔗 Ver projeto no GitHub
                </a>
            </p>
            <ul>
                <li><b>Tecnologias:</b> HTML5 e CSS3</li>
            </ul>
        </div>

        <div>
            <h3>2. US Open</h3>
            <p>Página informativa sobre o US Open</p>
            <p>
                <a href="https://guilhermepch.github.io/US-Open/" target="_blank">
                    🔗 Ver projeto no GitHub
                </a>
            </p>
            <ul>
                <li><b>Tecnologias:</b> HTML5 e CSS3</li>
            </ul>
        </div>
    </section>


    <section id="meu-hobby">
        <h2>Meu Hobby: Tênis</h2>
        
        <div class="galeria-hobby">
        <img src="/Portifolios/portfolio-guilherme/tenis.jpeg" alt="Foto no Torneio de Tênis" width="300">
        <img src="/Portifolios/portfolio-guilherme/comecotennis.jpg" alt="Primeiros Contatos com o Tênis" width="247">
    </div>

        <p>Comecei a jogar Tênis aos sete anos, por influência do meu pai. Depois de conhecer o esporte, ele começou a praticá-lo e me levou junto. Desde então, o tênis passou a fazer parte da minha vida.</p>

        <p>Durante a infância, fiz bastante aulas e pratiquei por alguns anos, até fazer uma pausa de aproximadamente quatro anos. Na adolescência, voltei a jogar e, com o tempo, passei a treinar com mais frequência e participar de jogos-treino. Atualmente, jogo na Academia de Tênis Dadão e também no Tênis Clube de Presidente Prudente. Já participei de alguns torneios na região, obtendo bons resultados.</p>

        <p>Hoje, o tênis representa muito mais do que apenas um esporte para mim. É uma forma de cuidar do meu corpo e da minha mente, além de ser um momento em que consigo me desligar de outras preocupações. A prática também mudou minha maneira de enxergar situações, não apenas dentro da quadra, mas na vida de forma geral.</p>

        <p>Gosto muito de acompanhar o tênis profissional e estou sempre buscando aprender e evoluir. Meu objetivo é participar de cada vez mais torneios e continuar aprimorando meu nível e minha qualidade técnica, sempre buscando ser melhor do que fui antes.</p>
    </section>


    <section>
        <h2>Contatos</h2>
        <p>Formas de contato e algumas redes:</p>
        <ul>
            <li><b>E-mail:</b> guilhermepch07@gmail.com</li>
            <li><b>LinkedIn:</b> <a href="https://www.linkedin.com/in/guilherme-pacheco-a41aa03b3/" target="_blank">Meu Perfil</a></li>
            <li><b>GitHub:</b> <a href="https://github.com/Guilhermepch" target="_blank">Meu GitHub</a></li>
        </ul>
    </section>


    <footer>
        <p>&copy; 2026 Guilherme. todos os direitos reservados.</p>
    </footer>

</body>
</html>
'''

        return html
