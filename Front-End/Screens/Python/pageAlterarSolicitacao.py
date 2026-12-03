import html
import sys

import cherrypy

sys.path.append("../../../Back-End")

from solicitacao import Solicitacao


class PaginaAlterarSolicitacao:
    rotaLista = "/rotalistagemsolicitacoes/"

    @cherrypy.expose()
    def index(self, id=None):
        idSolicitacao = self.converterId(id)
        if idSolicitacao is None:
            return self.mensagem("ID de solicitação inválido.")

        dados = Solicitacao().obterSolicitacao(idSolicitacao)
        if not dados:
            return self.mensagem("Solicitação não encontrada.")

        solicitacao = dados[0]
        idEscapado = html.escape(str(idSolicitacao), quote=True)
        return self.inicioHtml() + f'''
    <main class="formulario-solicitacao">
        <h1>Alterar solicitação</h1>
        <form action="/rotaalterarsolicitacao/salvar" method="post">
            <input type="hidden" name="id" value="{idEscapado}">
            {self.campo("Nome", "nome", solicitacao["sol_nome"])}
            {self.campo("E-mail", "email", solicitacao["sol_email"], "email")}
            {self.campo("Disciplina", "disciplina", solicitacao["sol_disciplina"])}
            {self.campo("Conteúdo", "conteudo", solicitacao["sol_conteudo"])}
            {self.campo("Data", "data", solicitacao["sol_data"], "date")}
            {self.campo("Horário", "horario", solicitacao["sol_horario"], "time")}
            <label for="descricao">Detalhes</label>
            <textarea id="descricao" name="descricao" rows="5">{self.escapar(solicitacao["sol_detalhes"])}</textarea>
            <button type="submit">Salvar alterações</button>
            <a class="botao-voltar" href="{self.rotaLista}">Cancelar</a>
        </form>
    </main>
</body>
</html>
'''

    @cherrypy.expose()
    def salvar(self, id, nome, email, disciplina, conteudo,
               data, horario, descricao):
        if cherrypy.request.method != "POST":
            raise cherrypy.HTTPError(405, "Use o formulário para alterar a solicitação.")

        idSolicitacao = self.converterId(id)
        if idSolicitacao is None:
            return self.mensagem("ID de solicitação inválido.")

        solicitacao = Solicitacao()
        solicitacao.set_id(idSolicitacao)
        solicitacao.set_nome(nome)
        solicitacao.set_email(email)
        solicitacao.set_disciplina(disciplina)
        solicitacao.set_conteudo(conteudo)
        solicitacao.set_data(data)
        solicitacao.set_horario(horario)
        solicitacao.set_detalhes(descricao)

        if solicitacao.alterar() == 0:
            return self.mensagem("Não foi possível alterar a solicitação.")

        raise cherrypy.HTTPRedirect(self.rotaLista + "?sucesso=alteracao")

    def inicioHtml(self):
        return '''<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Alterar solicitação</title>
    <link rel="stylesheet" href="/Styles/style.css">
    <link rel="stylesheet" href="/Styles/solicitacoes.css">
</head>
<body>
'''

    def mensagem(self, texto):
        return (
            self.inicioHtml()
            + '<main class="conteudo-solicitacoes"><p>'
            + html.escape(texto)
            + f'</p><a class="botao-voltar" href="{self.rotaLista}">Voltar</a></main>'
            + "</body></html>"
        )

    @staticmethod
    def campo(rotulo, nome, valor, tipo="text"):
        valorEscapado = html.escape(str(valor or ""), quote=True)
        return f'''
            <label for="{nome}">{rotulo}</label>
            <input id="{nome}" type="{tipo}" name="{nome}" value="{valorEscapado}">
'''

    @staticmethod
    def escapar(valor):
        if valor is None:
            return ""
        return html.escape(str(valor))

    @staticmethod
    def converterId(valor):
        try:
            idSolicitacao = int(valor)
        except (TypeError, ValueError):
            return None
        return idSolicitacao if idSolicitacao >= 0 else None
