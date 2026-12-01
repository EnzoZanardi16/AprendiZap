import cherrypy


class PaginaAdriano():

    @cherrypy.expose()
    def index(self):
        html = '''
    ```html
<!DOCTYPE html>
<html lang="pt-br">

<head>
    <meta charset="UTF-8">
    <meta name="description" content="Portfólio de Adriano Yuuki">
    <title>Adriano Yuuki - Portfólio</title>

    <link rel="stylesheet" href="/Portifolios/portfolio-adriano/Portstyle.css" type="text/css">
</head>

<body>
    <a name="home"></a>

    <header class="home">
        <nav>
            <ul>
                <li><a href="#home">HOME</a></li>
                <li><a href="#sobre">SOBRE</a></li>
                <li><a href="#projetos">PROJETOS</a></li>
                <li><a href="#contato">CONTATO</a></li>
            </ul>
        </nav>
    </header>

    <section class="capa">
        <img src="/Portifolios/portfolio-adriano/assests/Principal.png" alt="Capa do portfólio">
    </section>
    
    <a name="sobre"></a>
    <section class="sobre">
        <h1>SOBRE MIM</h1>
        <div class="sobre-conteudo">
            <div class="coluna-esquerda">
                <div class="formacoes">
                    <h2>FORMAÇÕES</h2>
                    <div class="formacoes-lista">
                        <div class="formacao">
                            <img src="/Portifolios/portfolio-adriano/assests/unoeste.png" alt="Unoeste">
                            <h3>Design Gráfico</h3>
                            <p>Formando término 2025</p>

                        </div>

                        <div class="formacao">
                            <img src="/Portifolios/portfolio-adriano/assests/unoeste.png" alt="Unoeste">
                            <h3>Sistema e Informação</h3>
                            <p>Inicio 2026</p>
                        </div>
                    </div>
                </div>

                <div class="habilidades">
                    <h2>HABILIDADES</h2>
                    <ul>
                        <li>Criação de Identidades Visuais</li>
                        <li>Criação de Protótipos</li>
                        <li>VideoMaker</li>
                        <li>Social Media</li>
                        <li>Trafego Pago</li>
                    </ul>
                </div>
            </div>

            <div class="coluna-direita">
                <div class="programas">
                    <h2>PROGRAMAS</h2>
                    <div class="programas-lista">
                        <div class="programa">
                            <img src="/Portifolios/portfolio-adriano/assests/after-effects.png" alt="After Effects">
                            <p>After Effect</p>
                        </div>

                        <div class="programa">
                            <img src="/Portifolios/portfolio-adriano/assests/illustrator.png" alt="Illustrator">
                            <p>Ilustrator</p>
                        </div>

                        <div class="programa">
                            <img src="/Portifolios/portfolio-adriano/assests/photoshop.png" alt="Photoshop">
                            <p>Photoshop</p>
                        </div>

                        <div class="programa">
                            <img src="/Portifolios/portfolio-adriano/assests/premiere.png" alt="Premiere">
                            <p>Premiere</p>
                        </div>

                        <div class="programa">
                            <img src="/Portifolios/portfolio-adriano/assests/figma.png" alt="Figma">
                            <p>Figma</p>
                        </div>
                    </div>
                </div>


                <div class="experiencias">
                    <h2>EXPERIÊNCIAS PROFISSIONAIS</h2>
                    <h3>TERRA PARQUE | 02/2026 - 06/2026 </h3>
                    <p>Atividades Realizadas:</p>
                    <p>
                        Designer Junior<br>
                        Roterista<br>
                        VideoMaker<br>
                        Responsavel por Captação de Eventos<br>

                    </p>
                </div>
            </div>
        </div>

        <a name="contato"></a>
        <div class="contato">
            <h2>CONTATO</h2>
            <div class="contato-lista">
                <a class="contato-card" href="https://w.app/vn97ga">
                    <img src="/Portifolios/portfolio-adriano/assests/whatsapp.png" alt="WhatsApp">
                    <p>WhatsApp</p>
                </a>
                <a class="contato-card" href="https://www.instagram.com/yuukiadr/">
                    <img src="/Portifolios/portfolio-adriano/assests/instagram.png" alt="Instagram">
                    <p>Instagram</p>
                </a>
            </div>
        </div>
    </section>


    <a name="projetos"></a>
    <section class="projetos">
        <h1>PROJETOS</h1>
        <div class="galeria">
            <div class="coluna-projetos">
                <a href="https://www.behance.net/gallery/235456337/Manual-de-identidade-CHOCOLINO">
                    <img src="/Portifolios/portfolio-adriano/assests/project-01.png" alt="Manual de Identidade Chocollino">
                </a>

                <a href="https://www.behance.net/gallery/235239361/Branding-DK-AUDIO">
                    <img src="/Portifolios/portfolio-adriano/assests/project-02.png" alt="Projeto DK">
                </a>

                <a href="https://www.behance.net/adrianoyuuki">
                    <img src="/Portifolios/portfolio-adriano/assests/project-04.png" alt="Prime Agendas">
                </a>

                <a href="https://www.behance.net/gallery/234854467/Identidade-YU-Design">
                    <img src="/Portifolios/portfolio-adriano/assests/project-05.png" alt="Manual de Identidade YU">
                </a>

                <a href="https://www.behance.net/gallery/224278401/Cria-de-Leao">
                    <img src="/Portifolios/portfolio-adriano/assests/project-07.png" alt="Identidade Cria">
                </a>
            </div>

            <div class="coluna-projetos">
                <a href="https://www.behance.net/gallery/235038467/Rebranding-PORKS">
                    <img src="/Portifolios/portfolio-adriano/assests/project-06.png" alt="Manual de Identidade Porks">
                </a>

                <a href="https://www.behance.net/gallery/241307261/Prototipo-DK-Audio">
                    <img src="/Portifolios/portfolio-adriano/assests/project-03.png" alt="Prototipo DK">
                </a>

                <a href="https://www.behance.net/gallery/241319535/Designs-in-Prime">
                    <img src="/Portifolios/portfolio-adriano/assests/project-09.png" alt="Cardapios">
                </a>

                <a href="https://www.behance.net/adrianoyuuki">
                    <img src="/Portifolios/portfolio-adriano/assests/project-10.png" alt="NC">
                </a>

                <a href="https://www.behance.net/gallery/227141575/Clube-de-criacao">
                    <img src="/Portifolios/portfolio-adriano/assests/project-08.png" alt="Projeto Cria de Leão 2025">
                </a>
            </div>
        </div>
    </section>
</body>
</html>
'''

        return html
