import cherrypy


class PaginaBlog():
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        html = self.topo
        html += '''<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Blog e Artigos</title>
    <link rel="stylesheet" href="/Styles/style.css">
    <link rel="stylesheet" href="/Styles/blog.css">  
</head>
<body>
    <main class="blog-container">

        <section class="blog-intro">
            <h1>BLOG E ARTIGOS</h1>
            <p>Conteúdos para apoiar sua aprendizagem, organização e preparação acadêmica.</p>
        </section>

        <section class="blog-categorias">
            <button class="btn-categoria active">Todos</button>
            <button class="btn-categoria">Estudos</button>
            <button class="btn-categoria">Provas e ENEM</button>
            <button class="btn-categoria">Aprendizagem</button>
            <button class="btn-categoria">Inclusão</button>
            <button class="btn-categoria">Voluntariado</button>
        </section>

        <div class="secao-titulo">
            <h2>CONTEÚDOS PARA APRENDER MELHOR</h2>
            <p>Artigos educativos para apoiar estudantes dentro e fora da sala de aula.</p>
        </div>

        <section class="blog-artigos">

            <article class="card-artigo">
                <img src="/Assets/noticia_1.png" alt="Técnicas de estudo">
                <span class="card-tag">Técnicas de Estudo</span>
                <h3>Como estudar melhor sem aumentar o tempo de estudo</h3>
                <p>Conheça técnicas simples para revisar conteúdos, organizar sessões de estudo e aproveitar melhor o tempo disponível.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://guiadoestudante.abril.com.br/estudo/6-macetes-para-ser-mais-produtivo-e-organizado-em-2025/'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_2.png" alt="Concentração">
                <span class="card-tag">Concentração</span>
                <h3>Como melhorar a concentração durante os estudos</h3>
                <p>Veja estratégias para reduzir distrações, preparar o ambiente e manter o foco por períodos de estudo mais produtivos.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://enem.proenem.com.br/como-melhorar-a-concentracao-nos-estudos/'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_3.png" alt="Organização">
                <span class="card-tag">Organização</span>
                <h3>Organize sua rotina de estudos de forma realista</h3>
                <p>Aprenda a distribuir tarefas ao longo da semana sem deixar atividades importantes acumularem.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://brasilescola.uol.com.br/dicas-de-estudo/rotina-estudos-oito-passos.htm'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_4.png" alt="Preparação para Provas">
                <span class="card-tag">Preparação para Provas</span>
                <h3>O que fazer antes de uma prova importante</h3>
                <p>Descubra como revisar conteúdos, resolver exercícios e organizar os últimos dias antes de uma avaliação.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://guiadoestudante.abril.com.br/enem/enem-2026-5-auloes-online-para-revisar-os-principais-temas-na-vespera-da-prova/'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_5.png" alt="Planejamento">
                <span class="card-tag">Planejamento</span>
                <h3>Como montar um cronograma de estudos</h3>
                <p>Crie um planejamento semanal que considere suas matérias, prioridades, pausas e tempo disponível.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://guiadoestudante.abril.com.br/estudo/como-montar-um-cronograma-de-estudos-para-2026/'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_6.png" alt="Educação Inclusiva">
                <span class="card-tag">Educação Inclusiva</span>
                <h3>Aprendizagem acessível para diferentes estudantes</h3>
                <p>Entenda por que adaptar estratégias e recursos pode tornar o processo de aprendizagem mais inclusivo e acolhedor.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://diversa.org.br/educacao-inclusiva/o-que-e-planejamento-pedagogico-inclusivo/o-que-sao-materiais-pedagogicos-acessiveis/'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_7.png" alt="Voluntariado">
                <span class="card-tag">Voluntariado</span>
                <h3>A importância de compartilhar conhecimento</h3>
                <p>Veja como o ensino voluntário pode apoiar estudantes e fortalecer uma comunidade de aprendizagem colaborativa.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://jornal.usp.br/diversidade/cursinhos-populares-da-usp-selecionam-educadores-para-o-segundo-semestre/'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_8.png" alt="Métodos de Aprendizagem">
                <span class="card-tag">Métodos de Aprendizagem</span>
                <h3>Métodos para aprender e revisar com mais eficiência</h3>
                <p>Conheça diferentes formas de estudar e escolha estratégias adequadas ao conteúdo e ao seu perfil de aprendizagem.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://periodicos.unievangelica.edu.br/index.php/educacaoemsaude/article/view/7479'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_9.png" alt="Vestibulares e ENEM">
                <span class="card-tag">Vestibulares e ENEM</span>
                <h3>Como se organizar para vestibulares e ENEM</h3>
                <p>Monte uma preparação equilibrada com teoria, exercícios, simulados, redação e acompanhamento do próprio progresso.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://www.spesedu.com.br/public/como-estudar-para-o-enem'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_10.png" alt="Dicas para Estudantes">
                <span class="card-tag">Dicas para Estudantes</span>
                <h3>Pequenas atitudes que ajudam na vida escolar</h3>
                <p>Veja dicas práticas para organizar materiais, acompanhar tarefas, pedir ajuda e desenvolver mais autonomia nos estudos.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://educador.brasilescola.uol.com.br/orientacoes/como-organizar-executar-as-tarefas-escolares.htm'">LEIA MAIS</button>
            </article>

            <article class="card-artigo">
                <img src="/Assets/noticia_11.png" alt="Outros Temas">
                <span class="card-tag">Outros Temas</span>
                <h3>Mais conteúdos para apoiar sua aprendizagem</h3>
                <p>Espaço para novos artigos sobre educação, tecnologia, desenvolvimento acadêmico e outros assuntos importantes para estudantes.</p>
                <button class="btn-ler-mais" onclick="window.location.href='https://brasilescola.uol.com.br/noticias/levantamento-tiktok-brasileiros-rede-estudar/3132902.html'">LEIA MAIS</button>
            </article>

        </section>

        </section>

        <section class="chamada-final">
            <div>
                <h2>NOVOS CONTEÚDOS PODEM SER ADICIONADOS</h2>
                <p>O Blog poderá receber outros temas relevantes e os botões "Leia mais" poderão direcionar para conteúdos externos com acesso público.</p>
            </div>
            <button class="btn-chamada">CONTEÚDO EDUCATIVO</button>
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
