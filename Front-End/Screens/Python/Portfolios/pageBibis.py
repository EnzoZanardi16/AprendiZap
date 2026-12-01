import cherrypy


class PaginaPort2():

    @cherrypy.expose()
    def index(self):
        html = '''
<!DOCTYPE html>

<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Meu Portfólio</title>
    <link rel="stylesheet" href="/Portifolios/portfolio-bibis/port2.css">
</head>
<body>

<h1>Meu Portfólio Pessoal - 2026</h1>

<h2>Sobre mim</h2>
<div class="sobre">
    <p>
        Meu nome é Gabriel Esquiçato Santos, tenho 18 anos e sou estudante de
        Sistemas de Informação. Gosto de tecnologia, música, futebol e vôlei.
    </p>
    <img src="/Portifolios/portfolio-bibis/eu2.png" alt=>
</div>


<h2>Minha formação</h2>
<ul>
    <li>Ensino Médio</li>
    <li>Cursando Sistemas de Informação na Unoeste</li>
</ul>

<h2>O que estou aprendendo</h2>
<ol>
    <li>HTML</li>
    <li>CSS</li>
    <li>Python</li>
    <li>Lógica de Programação</li>
    <li>Linguagem C</li>
</ol>

<h2>Meus hobbies</h2>
<table>
    <tr>
        <th>Hobby</th>
        <th>Descrição</th>
    </tr>
    <tr>
        <td>Futebol</td>
        <td>Gosto de acompanhar e jogar futebol.</td>
    </tr>
    <tr>
        <td>Música</td>
        <td>Gosto de tocar teclado e baixo.</td>
    </tr>
    <tr>
        <td>Tecnologia</td>
        <td>Tenho interesse em computadores e programação.</td>
    </tr>
</table>

<h2>Meus objetivos</h2>
<ul>
    <li>Terminar minha faculdade</li>
    <li>Aprender mais sobre programação</li>
    <li>Trabalhar na área de tecnologia</li>
    <li>Continuar aprendendo coisas novas</li>
</ul>

<h2>Links</h2>
<p><a href="https://www.google.com" target="_blank">Google</a></p>
<p><a href="https://www.unoeste.br/" target="_blank">Site da Unoeste</a></p>
<p><a href="https://www.instagram.com/gabriel_esq.s/" target="_blank"> Meu instagram</a> </p>

<h2>Contato</h2>
<p>Email: bielesq@gmail.com</p>

<footer>
    Meu Portfólio - 2026
</footer>

</body>
</html>
'''

        return html
