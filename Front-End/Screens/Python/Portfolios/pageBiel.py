import cherrypy


class PaginaBiel():

    @cherrypy.expose()
    def index(self):
        html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Portfólio pessoal Gabriel de Brito Colombo</title>
    <link rel="stylesheet" href="/Portifolios/portfolio-biel/biel.css">
    <meta name="author" content="Gabriel de Brito Colombo">
    <meta name="description" content="Olá, eu sou o Gabriel Brito e esse é meu portfólio profissional. Agradeço a sua visita!">
</head>

<body>
<a name="voltar"></a>

<div class="portfolio">

    <section class="principal">
        <div class="principal-text">
            <p class="eyebrow">DEV - ARTISTA - ILLUSTRATOR - ANIMADOR</p>
            <h1 class="titulo-principal">Portfolio</h1>
            <p class="autor">GABRIEL DE BRITO COLOMBO</p>
        </div>

        <div class="principal-img">
            <img class="logo-principal" src="/Portifolios/portfolio-biel/Logo_bell.jpeg" alt="Ilustração principal">
        </div>
    </section>

    <section class="section about">
        <div class="retrato">
            <img class="foto-perfil" src="/Portifolios/portfolio-biel/fotodeperfil.jpeg" alt="Foto da artista">
        </div>

        <div class="about-content">
            <div class="section-title">
                <span class="mark">✦</span>
                <h2>Quem eu sou?</h2>
            </div>

            <p>Olá me chamo Gabriel, atualmente sou um Bacharel de Sistemas de Informação.</p>
            <p>- Desenvolvedor de software em formação.</p>
            <p>- Desenvolvedor front-end.</p>
            <p>- Artista, ilustrador e ANIMADOR.</p>
        </div>
    </section>

    <section class="section mais-sobre">
        <div class="section-title">
            <span class="mark">✦</span>
            <h2>Um pouco mais sobre mim</h2>
        </div>

        <div class="mais-sobre-conteudo">
            <div class="bloco-sobre">
                <p class="subtitulo">✦ Hobbies</p>
                <p>- Desenhar ilustrar.</p>
                <p>- Atividades físicas variadas, Vôlei de preferência.</p>
                <p>- Conhecer lugares novos.</p>
                <p>- Criar coisas.</p>
                <p>- literatuta.</p>
                <p>- Assistir a séries e filmes.</p>
            </div>

            <div class="bloco-sobre">
                <p class="subtitulo">✦ Sonhos</p>
                <p>
                    - Viajar pelo mundo<br>
                    - Conseguir um emprego home-office<br>
                    - morar em um com estações bem definidas<br>
                    - Ter minha própria família
                </p>
            </div>
        </div>
    </section>

    <a name="contato"></a>
    <section class="section informacoes">

        <div class="coluna-info">
            <div class="info-card">
                <h3>CONTATOS</h3>

                <div class="contato-item">
                    <span class="icon">in</span>
                    <span>Gabriel de Brito Colombo</span>
                </div>

                <div class="contato-item">
                    <span class="icon">M</span>
                    <span>gabrielbcolombo30@gmail.com</span>
                </div>

                <div class="contato-item">
                    <span class="icon">➤</span>
                    <span>+55 18 99803-7206</span>
                </div>
            </div>

            <div class="info-card idiomas">
                <h3>IDIOMAS</h3>

                <div class="lingua">
                    <div class="language-head">
                        <span>pt</span>
                        <span>Português</span>
                    </div>
                    <div class="bars">
                        <span class="bar-active"></span>
                        <span class="bar-active"></span>
                        <span class="bar-active"></span>
                        <span class="bar-active"></span>
                        <span class="bar-active"></span>
                        <span class="bar"></span>
                    </div>
                    <small>Nativa.</small>
                </div>

                <div class="lingua">
                    <div class="language-head">
                        <span>es</span>
                        <span>Espanhol</span>
                    </div>
                    <div class="bars">
                        <span class="bar-active"></span>
                        <span class="bar"></span>
                        <span class="bar"></span>
                        <span class="bar"></span>
                        <span class="bar"></span>
                        <span class="bar"></span>
                    </div>
                    <small>Fala e entendimento básico</small>
                </div>
            </div>
        </div>

        <div class="info-card experiencia">
            <h3>Educação / Experiência</h3>

            <div class="timeline">
                <div class="timeline-item">
                    <strong>2026 — ...</strong>
                    <p>Bacharelado em Sistemas de Informação</p>
                    <p><a href="https://www.unoeste.br/campus/presidenteprudente">UNOESTE</a></p>
                    <p>ANIMAÇÕES<br>Autoral...</p>
                </div>

                <div class="timeline-item">
                    <strong>2025 — ...</strong>
                    <p>Frentista</p>
                    <p><a href="https://www.instagram.com/postoeconveniencia.pioneiro/">AUTO POSTO PIONEIRO</a></p>
                </div>

                <div class="timeline-item">
                    <strong>2023 — 2024</strong>
                    <p>Manobrista / Auxiliar de recepção</p>
                    <p><a href="https://jrhoteis.com.br/presidente-prudente/">JR HOTEL Presidente Prudente</a></p>
                </div>

                <div class="timeline-item">
                    <strong>2020 — ...</strong>
                    <p>Desenhos, animações autorais</p>
                </div>
            </div>
        </div>
    </section>

    <section class="section skills">
        <div class="section-title titulo-centralizado">
            <span class="mark">✦</span>
            <h2>MEUS PROJETOS</h2>
        </div>

        <p class="skills-description">Projetos autorais.</p>

        <div class="projetos-lista">
            <div class="projeto-card">
                <span>... Em progresso</span>
            </div>
        </div>
    </section>

    <section class="section skills">
        <div class="section-title titulo-centralizado">
            <span class="mark">✦</span>
            <h2>HABILIDADES COM</h2>
        </div>

        <p class="skills-description">Ferramentas de Desenvolvedor.</p>

        <div class="skills-list">
            <div class="skill">
                <div class="icones">PC</div>
                <span>PyCharm</span>
            </div>

            <div class="skill">
                <div class="icones">Vs</div>
                <span>Visual Studio<br>Code</span>
            </div>

            <div class="skill">
                <div class="icones">Dev<br>+++</div>
                <span>Dev c++</span>
            </div>

            <div class="skill">
                <div class="icones icone-redondo">C</div>
                <span>Canva</span>
            </div>

            <div class="skill">
                <div class="icones">5</div>
                <span>HTML</span>
            </div>

            <div class="skill">
                <div class="icones">3</div>
                <span>CSS</span>
            </div>
        </div>

        <p class="skills-description segunda-lista">Ferramentas de ilustração e animação.</p>

        <div class="skills-list skills-list-4">
            <div class="skill">
                <div class="icones icone-redondo">iP</div>
                <span>ibisPaint X</span>
            </div>

            <div class="skill">
                <div class="icones icone-redondo">O</div>
                <span>Fomz</span>
            </div>

            <div class="skill">
                <div class="icones">XP<br>pen</div>
                <span>XPPen<br>Tablet</span>
            </div>

            <div class="skill">
                <div class="icones icone-redondo"></div>
                <span>Krita</span>
            </div>
        </div>
    </section>

    <section class="section chamada-final">
        <h2>✦ Gostou do que viu?</h2>
        <p>Entre em contato: <a href="#contato">aqui</a></p>
    </section>

    <footer>
        <span>@ 2026 Bell</span>
        <a href="#voltar">Voltar ao topo</a>
        <span>DEV * ARTISTA * ILUSTRADOR * ANIMADOR</span>
    </footer>

</div>
</body>
</html>
'''

        return html
