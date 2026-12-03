import cherrypy
import os 

local_dir = os.path.dirname(__file__)

from pageFAQ import PaginaFAQ
from pageSolicitacao import PaginaSolicitacoes
from pageListaSolicitacoes import PaginaListaSolicitacoes
from pageAlterarSolicitacao import PaginaAlterarSolicitacao
from pageVoluntario import PaginaVoluntario
from pageBlog import PaginaBlog
from pageCadastro import PaginaCadastro
from pageConteudos import PaginaConteudos
from pageIndex import PaginaIndex
from pageMainProfessores import PaginaMainProfessores
from pagePortfolio import PaginaPortfolio
from pageReforco import PaginaReforco
from Disciplinas.pageBio import PaginaBio
from Disciplinas.pageCie import PaginaCie
from Disciplinas.pageFis import PaginaFis
from Disciplinas.pageGeo import PaginaGeo
from Disciplinas.pageHis import PaginaHis
from Disciplinas.pageInf import PaginaInf as PaginaInfDisciplina
from Disciplinas.pageIng import PaginaIng
from Disciplinas.pageMat import PaginaMat
from Disciplinas.pagePor import PaginaPor
from Disciplinas.pageQui import PaginaQui
from Portfolios.pageAdriano import PaginaAdriano
from Portfolios.pageBibis import PaginaPort2
from Portfolios.pageBiel import PaginaBiel
from Portfolios.pageEnzo import PaginaEnzo
from Portfolios.pageGui import PaginaGui
from Portfolios.pageKevyn import PaginaKevyn

class Principal():
    topo = open("../cabeçalho.html", encoding="utf-8").read()
    @cherrypy.expose()
    def index(self):
        html = self.topo
        html = html + '''<br/>
        <!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Home</title>
    <link rel="stylesheet" href="/Styles/style.css">
    <link rel="stylesheet" href="/Styles/main.css">
    
</head>
<body>

    <main>
        <img id="img_inicial" style="margin-top: 3%;" src="/Assets/Banner Inicial.png" alt="">
        <section id="conteudo01">
            <aside id="conteudo01-aside">
                <p class="texto-apresentacao"><strong>AprendiZap</strong> tem como missão facilitar o acesso ao conhecimento por meio da colaboração e do ensino voluntário. A plataforma busca conectar alunos que precisam de reforço escolar a professores e voluntários dispostos a compartilhar seus conhecimentos, oferecendo um ambiente simples, acessível e organizado. Seu objetivo é divulgar disciplinas, conteúdos educativos, professores cadastrados, horários disponíveis e oportunidades de aulas, além de permitir a simulação da solicitação de reforço escolar. Dessa forma, o AprendiZap aproxima estudantes e educadores, incentivando a aprendizagem, a troca de conhecimento e o apoio à educação.</p>
                <div class="indicadores">
                    <div class="indicador">
                        <h2>ALUNOS AJUDADOS</h2>
                        <p>+1.250</p>
                    </div>
                    <div class="indicador">
                        <h2>MELHORA NO DESEMPENHO</h2>
                        <p>+38%</p>
                    </div>
                    <div class="indicador">
                        <h2>PROFESSORES VOLUNTÁRIOS</h2>
                        <p>+180</p>
                    </div>
                    <div class="indicador">
                        <h2>AULAS REALIZADAS</h2>
                        <p>+3.500</p>
                    </div>
                </div>
            </aside>
            <img id="Banner-informativo" src="/Assets/Banner_informativo.png" alt="Estudante sorrindo com elementos relacionados à educação">
        </section>

        <section class="area-conteudo" id="disciplinas">
            <h1>Disciplinas</h1>
            <p class="subtitulo">Disciplinas mais procuradas</p>
            <div class="lista-cartoes">
                <article class="cartao cartao-disciplina">
                    <img src="/Assets/Matematica.png" alt="Material de Matemática">
                    <h2>Matemática</h2>
                </article>
                <article class="cartao cartao-disciplina">
                    <img src="/Assets/Portugues.png" alt="Material de Português">
                    <h2>Português</h2>
                </article>
                <article class="cartao cartao-disciplina">
                    <img src="/Assets/fisica.png" alt="Material de Física">
                    <h2>Física</h2>
                </article>
                <article class="cartao cartao-disciplina">
                    <img src="/Assets/Ciencias.png" alt="Material de Ciências">
                    <h2>Ciências</h2>
                </article>
            </div>
            <a href="/rotareforco/"><button class="botao-mais" type="button">VEJA MAIS</button></a>
        </section>

        <section class="area-conteudo" id="professores">
            <h1>Professores</h1>
            <p class="subtitulo">Professores voluntários que temos</p>
            <div class="lista-cartoes">
                <article class="cartao cartao-professor">
                    <img src="/Assets/jose_almeida_398x475.png" alt="Professor José Almeida">
                    <h2>Guilherme Feiras</h2>
                    <p>Física - Matemática</p>
                </article>
                <article class="cartao cartao-professor">
                    <img src="/Assets/mariana_costa_398x475.png" alt="Professora Mariana Costa">
                    <h2>Kreusa Rodrigues</h2>
                    <p>Fisioterapia</p>
                </article>
                <article class="cartao cartao-professor">
                    <img src="/Assets/carla_mendes_398x475.png" alt="Professora Carla Mendes">
                    <h2>Lunna Freitas</h2>
                    <p>Radiologia</p>
                </article>
                <article class="cartao cartao-professor">
                    <img src="/Assets/rafael_duarte_398x475.png" alt="Professor Rafael Duarte">
                    <h2>Felipe Holanda</h2>
                    <p>Ciências - Biologia</p>
                </article>
            </div>
            <a href="/rotaprofessores/"><button class="botao-mais" type="button">VEJA MAIS</button></a>
        </section>

        <section class="secao-comunidade" aria-label="Voluntariado e reforço escolar">
            <article class="bloco-informativo">
                <img src="/Assets/Voluntário.png" alt="Quero ser voluntário: se cadastrar">
                <div class="texto-informativo">
                    <h2>Compartilhe seu conhecimento</h2>
                    <p>Os Professores Voluntários do AprendiZap são pessoas dispostas a compartilhar seus conhecimentos e ajudar alunos que precisam de apoio escolar. Eles podem oferecer aulas de reforço, explicar conteúdos, tirar dúvidas e indicar materiais para complementar os estudos.
O objetivo é aproximar quem precisa aprender de quem deseja ensinar, criando uma rede colaborativa que valoriza a educação, a troca de conhecimento e o desenvolvimento dos estudantes <br> <br></p>
                    <a href="/rotavoluntario/">Quero ser voluntário</a>
                </div>
            </article>

            <article class="bloco-informativo">
                <div class="texto-informativo">
                    <h2>Precisa de reforço?</h2>
                    <p>O Projeto de Reforço do AprendiZap conecta alunos que precisam de ajuda escolar com professores e voluntários disponíveis para apoiar seus estudos. Pela plataforma, o estudante pode escolher a disciplina, consultar horários e solicitar uma aula de reforço.
O objetivo é facilitar o acesso ao aprendizado, esclarecer dúvidas e contribuir para a melhoria do desempenho escolar de forma simples e colaborativa. <br> <br></p>
                    <a href="/rotaprofessores/">Encontrar um professor</a>
                </div>
                <img src="/Assets/Reforço.png" alt="Preciso de reforço: solicitar reforço">
            </article>
        </section>

        <section class="perguntas-frequentes" id="faq">
            <h1>Dúvidas frequentes</h1>
            <div class="caixa-faq">
                <details>
                    <summary>O que é o AprendiZap?</summary>
                    <p>
                        O AprendiZap é uma plataforma criada para conectar estudantes que precisam de reforço escolar com professores voluntários dispostos a compartilhar seus conhecimentos.
                    </p>
                </details>

                <details>
                    <summary>Como posso solicitar uma aula de reforço?</summary>
                    <p>
                        Para solicitar reforço, acesse a opção "Reforço" no menu, preencha os dados solicitados e informe a disciplina e o conteúdo em que precisa de ajuda.
                    </p>
                </details>

                <details>
                    <summary>As aulas são gratuitas?</summary>
                    <p>
                        A proposta do AprendiZap é conectar estudantes com professores voluntários. As condições do atendimento são apresentadas no momento da solicitação.
                    </p>
                </details>

                <details>
                    <summary>Quem pode se cadastrar como professor voluntário?</summary>
                    <p>
                        Professores, estudantes universitários e profissionais da área da educação podem se cadastrar para compartilhar seus conhecimentos e ajudar alunos que precisam de reforço.
                    </p>
                </details>

                <details>
                    <summary>Quais disciplinas estão disponíveis para reforço?</summary>
                    <p>
                        A plataforma disponibiliza diferentes disciplinas para reforço, como Matemática, Português, Física e Ciências, de acordo com os professores voluntários cadastrados.
                    </p>
                </details>
            </div>
        </section>

        <section class="secao-blog" id="blog">
            <h1>BLOG</h1>
            <div>
                <article class="artigo-blog">
                    <img src="/Assets/Blog 1.png" alt="Professora ajudando um estudante com os estudos">
                    <div>
                        <h2>A importância do reforço escolar no aprendizado</h2>
                        <p>O reforço escolar ajuda a revisar conteúdos, esclarecer dúvidas e desenvolver mais confiança nos estudos.</p>
                    </div>
                </article>
                <article class="artigo-blog">
                    <img src="/Assets/Blog 2.png" alt="Professora e estudantes usando um computador para aprender">
                    <div>
                        <h2>Tecnologia como aliada na educação</h2>
                        <p>As ferramentas digitais ampliam o acesso a conteúdos e criam novas formas de aprender e ensinar.</p>
                    </div>
                </article>
                <article class="artigo-blog">
                    <img src="/Assets/Blog 3.png" alt="Professora voluntária estudando com crianças">
                    <div>
                        <h2>Voluntariado que transforma a educação</h2>
                        <p>Compartilhar conhecimento contribui para uma comunidade mais colaborativa e acessível.</p>
                    </div>
                </article>
            </div>
            <a href="/rotablog/"><button class="botao-mais" type="button">VEJA MAIS</button></a>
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

server_config={
'server.socket_host': '127.0.0.1',
'server.socket_port': 8080
}
cherrypy.config.update(server_config)

#Para que o cherrypy possa encontrar os arquivos dentro do diretório da aplicação
local_config = {
    "/":{"tools.staticdir.on":True,
         "tools.staticdir.dir":local_dir},
    "/Styles":{"tools.staticdir.on":True,
               "tools.staticdir.dir":local_dir + "/../../Styles"},
    "/Assets":{"tools.staticdir.on":True,
               "tools.staticdir.dir":local_dir + "/../../Assets"},
    "/Portifolios":{"tools.staticdir.on":True,
                    "tools.staticdir.dir":local_dir + "/../Portifolios"},
}

#objetos utilizados para rota de navegação
root = PaginaIndex()
root.rotaprincipal = Principal()
root.rotafaq = PaginaFAQ()
root.rotasolitacao = PaginaSolicitacoes()
root.rotalistagemsolicitacoes = PaginaListaSolicitacoes()
root.rotaalterarsolicitacao = PaginaAlterarSolicitacao()
root.rotavoluntario = PaginaVoluntario()
root.rotablog = PaginaBlog()
root.rotacadastro = PaginaCadastro()
root.rotaconteudos = PaginaConteudos()
root.rotaprofessores = PaginaMainProfessores()
root.rotaportfolio = PaginaPortfolio()
root.rotareforco = PaginaReforco()
root.rotabio = PaginaBio()
root.rotacie = PaginaCie()
root.rotafis = PaginaFis()
root.rotageo = PaginaGeo()
root.rotahis = PaginaHis()
root.rotainf = PaginaInfDisciplina()
root.rotaing = PaginaIng()
root.rotamat = PaginaMat()
root.rotapor = PaginaPor()
root.rotaqui = PaginaQui()
root.rotaadriano = PaginaAdriano()
root.rotabibis = PaginaPort2()
root.rotabiel = PaginaBiel()
root.rotaenzo = PaginaEnzo()
root.rotagui = PaginaGui()
root.rotakevyn = PaginaKevyn()
cherrypy.quickstart(root,config=local_config)
