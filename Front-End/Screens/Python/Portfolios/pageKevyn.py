import cherrypy


class PaginaKevyn():

    @cherrypy.expose()
    def index(self):
        html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Portfólio de kevyn</title>
<link rel="stylesheet" href="/Portifolios/portfolio-kevyn/kevyn.css">
</head>
<body>

<nav>
  <div class="logo">KEVYN</div>
  <ul class="nav-links">
    <li><a href="#home" class="active">HOME</a></li>
    <li><a href="#sobre">SOBRE</a></li>
    <li><a href="#projetos">PROJETOS</a></li>
    <li><a href="#contato">LINKS</a></li>
  </ul>
</nav>

<section id="home" class="hero">
  <div class="glow glow-1"></div>
  <div class="glow glow-2"></div>
  <div class="glow glow-3"></div>
  <div class="streak"></div>

  <div class="content">
    <div class="hero-top">
      <img src="/Portifolios/portfolio-kevyn/foto.jpeg" alt="Foto de Kevyn Rodrigues" class="profile-photo">
      <h1>KEVYN<span>RODRIGUES</span></h1>
    </div>
    <p class="description">
      Estudante de BSI, Unoeste, 2º semestre. Interesse em desenvolvimento web. Este portfólio tem como exemplo de estudo, para aprimorar minhas habilidades em HTML e CSS.
    </p>
  </div>
</section>

<section id="sobre" class="section">
  <div class="glow glow-4"></div>
  <div class="glow glow-5"></div>

  <h2>Sobre</h2>
  <p>
    Sou um estudante de programação, atualmente cursando o 2º semestre. Tenho interesse em desenvolvimento web e estou sempre buscando aprender novas tecnologias e aprimorar minhas habilidades.<br>
    Meu hobby é jogar, gosto de jogar jogos FPS como Valorant, atualmente Ascendente I. Além disso, gosto de assistir animes e séries.
  </p>

  <figure class="hobby-photo">
    <img src="/Portifolios/portfolio-kevyn/valorant.jpeg" alt="Setup jogando, tela mostrando a tela de partida ranqueada">
    <figcaption>setup.jpg</figcaption>
  </figure>

  <p>
    Ja possuo experiencia em estágio — Fórum Judicial de Mirante do Paranapanema<br>
    Período: 04/2024 a 12/2025<br>
    Atuei como estagiário no Fórum Judicial de Mirante do Paranapanema, auxiliando na rotina de Civel. Entre as principais atividades desenvolvidas estavam a análise e organização de processos físicos e digitais, elaboração de minutas de despachos e certidões, acompanhamento de audiências e apoio à equipe de magistrados e servidores no cumprimento de prazos processuais.<br>
    A experiência permitiu aplicar na prática conceitos estudados em disciplinas como Direito Processual Civil, além de desenvolver habilidades de organização, atenção a detalhes e compreensão do funcionamento do sistema judiciário. O contato direto com processos reais também contribuiu para uma visão mais clara sobre a rotina forense e as diferentes áreas de atuação jurídica.<br>
  </p>
</section>

<section id="projetos" class="section">
  <div class="glow glow-6"></div>
  <div class="glow glow-7"></div>

  <h2>Projetos</h2>
  <div class="projects-grid">
    <div class="project-card">
      <h3>Nao ha projetos</h3>
      <p>Os projetos ainda nao foram feitos.</p>
    </div>
  </div>
</section>

<section id="contato" class="section">
  <div class="glow glow-8"></div>
  <div class="glow glow-9"></div>

  <h2>Links</h2>
  <form id="contact-form" class="contact-form">
    <a class="link" href="https://www.instagram.com/d3m_kevyn/" target="_blank">Instagram</a>
    <a class="link" href="https://www.unoeste.br/" target="_blank">Unoeste</a>
  </form>
  <p id="form-feedback" class="form-feedback"></p>
</section>

</body>
</html>

'''

        return html
