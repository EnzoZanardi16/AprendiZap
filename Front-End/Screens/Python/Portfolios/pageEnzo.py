import cherrypy


class PaginaEnzo():


    @cherrypy.expose()
    def index(self):
        html = '''<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enzo_Zanardi</title>
    <link rel="stylesheet" href="/Portifolios/portfolio-enzo/enzo.css">
</head>
<body>
    <div class="blur">
        <header>
        
        <div id="topo">
            <p>Desenvolvedor Web (ADS)</p>
            <p>Estudante de BSI (FIPP/Unoeste)</p>
        </div>
        <div class="area_titulo">
            <h1 id="titulo_principal">PORTIFOLIO</h1>
        </div>
            
        
        
        <section id="conteudos_laterais">
            <asides>
                <h2 id="dizeres">Aprender <br>
                    Aprimorar &
                    Criar</h2>
            </asides>
            <img id="eu" src="/Portifolios/portfolio-enzo/Assets/Eu-remaster.png" alt="Enzo">
            <asides id="pai_textinho">
                <p id="textinho">
                    Busco aplicar meu aprendizado e entusiasmo <br>
                    em projetos desafiadores e buscar oportunidades
                    para iniciar minha
                     <br> carreira na área de TI.
                </p>
            </asides>
        </section>
    </header>

    <main>
        <div id="caixa_prtojetos_titulos">
            <h2 class="titulo-secundario">Projetos Selecionados</h2>
            <div>
                <a style="text-decoration: none; color: snow;" href="https://github.com/EnzoZanardi16">
                    <h2 class="titulo-secundario">Ver Tudo =></h2>
                </a>
                
            </div>
        </div>
        <div id="projetos_caixa">
            <section class="projeto">
                <div>
                    <h3>Tipos De Ondas</h3>
                    <p>Trabalho escolar de física</p>
                </div>
                <img src="/Portifolios/portfolio-enzo/Assets/Projeto_onda.png" alt="" class="projeto-img">
                <ul class="menu-projeto">
                    <li class="topico">HTML</li>
                    <li class="topico">CSS</li>
                    <li class="topico">Ciências</li>
                </ul>
            </section>
            <section class="projeto">
                <div>
                    <h3>Projeto De Contagem Otimizada C.O.S</h3>
                    <p>Projeto em grupo para contagem</p>
                </div>
                <img src="/Portifolios/portfolio-enzo/Assets/Projeto_C.O.S.png" alt="" class="projeto-img">
                <ul class="menu-projeto">
                    <li class="topico">PHP</li>
                    <li class="topico">Bootstrap</li>
                    <li class="topico">Login</li>
                </ul>
            </section>
            <section class="projeto">
                <div>
                    <h3>Mini hacktaon</h3>
                    <p>Atividade para treino sob pressão</p>
                </div>
                <img src="/Portifolios/portfolio-enzo/Assets/Projeto_hackaton.png" alt="" class="projeto-img">
                <ul class="menu-projeto">
                    <li class="topico">Hackaton</li>
                    <li class="topico">HTML</li>
                    <li class="topico">CSS</li>
                </ul>
            </section>
        </div>

        <div id="habilidades_caixa">
            <section class="ferramentas_vo">
                <h2 class="titulo-secundario">Minha Jornada</h2>
                <div id="acabou_ideia_de_id">
                    <aside>                
                        <ol id="topicos">
                            <li class="ponto">Ensino Médio <p class="semideia">SESI — (2023 – 2025)</p></li>
                            <li class="ponto">Análise e Desenvolvimento de Sistemas (ADS)<p class="semideia">SENAI — (2024 – 2025)</p></li>
                            <li class="ponto">Sistemas de Informação (BSI)<p class="semideia">FIPP / Unoeste — (2026 – 2029)</p></li>
                        </ol>
                    </aside>
                    <!-- img id="Laravel" src="/Assets/image.png" alt="Laravel"> -->
                </div>



            </section>
            <section class="ferramentas_vo">
                <h2 class="titulo-secundario">Ferramentas que uso</h2>
                <div id="ferramentas_pai">
                        <ul class="ferramentas_menu">
                            <li class="ferramenta"><a href="https://laravel.com">Laravel</a></li>
                            <li class="ferramenta"><a href="https://www.php.net">PHP</a></li>
                            <li class="ferramenta"><a href="https://www.w3schools.com/html/html_intro.asp">HTML</a></li>
                            <li class="ferramenta"><a href="https://www.w3schools.com/css/">CSS</a></li>
                        </ul>
                    
                        <ul class="ferramentas_menu">
                            <li class="ferramenta"><a href="https://react.dev">REACT</a></li>
                            <li class="ferramenta"><a href="https://github.com">Git</a></li>
                            <li class="ferramenta"><a href="https://www.mysql.com">MySQL</a></li>
                            <li class="ferramenta"><a href="https://getbootstrap.com">Bootstrap</a></li>
                        </ul>
                </div>

            </section>
        </div>
    </main>

    <footer>
        <!--<div>
            <section></section>
            <section></section>
            <section></section>
        </div>-->
        
        <div id="contatinho" class="coluna">
            <ul class="menu-projeto">
                <li class="contato">E-mail: enzo.zanardi48@gmail.com</li>
                <li class="contato"><a href="www.linkedin.com/in/enzo-silva-zanardi-7611623a0">Linkedin: www.linkedin.com/in/enzo-silva-zanardi-7611623a0</a></li>
            </ul>
            <ul class="menu-projeto">
                <li class="contato"><a href="github.com/EnzoZanardi16">GitHub: github.com/EnzoZanardi16</a></li>
                <li class="contato">Telefone: +55 (18)997272712</li>
            </ul>
        </div>
        <div id="Final">
            <h2 class="titulo-secundario estica">OBRIGADO PELA VISITA</h2>
            <img src="/Portifolios/portfolio-enzo/Assets/Eu2-cortado.png" alt="" id="eu2">
        </div>
    </footer>
    </div>
    

</body>
</html>
'''

        return html
