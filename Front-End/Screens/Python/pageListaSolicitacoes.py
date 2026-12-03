import html
import sys

import cherrypy

sys.path.append("../../../Back-End")

from solicitacao import Solicitacao


class PaginaListaSolicitacoes:
    topo = open("../cabeçalho.html", encoding="utf-8").read()
    rota = "/rotalistagemsolicitacoes/"

    @cherrypy.expose()
    def index(self, sucesso=None):
        return self.montarTabela(sucesso)

    def montarTabela(self, sucesso=None):
        htmlPagina = self.inicioHtml("Solicitações") + '''
    <main class="conteudo-solicitacoes">
        <h1>Solicitações de reforço</h1>
        <div class="tabela-solicitacoes">
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Nome</th>
                        <th>E-mail</th>
                        <th>Disciplina</th>
                        <th>Conteúdo</th>
                        <th>Data</th>
                        <th>Horário</th>
                        <th>Detalhes</th>
                        <th>ID do usuário</th>
                        <th>Ações</th>
                    </tr>
                </thead>
                <tbody>
'''
        dados = Solicitacao().obterSolicitacoes()

        if not dados:
            htmlPagina += '<tr><td colspan="10">Nenhuma solicitação cadastrada.</td></tr>'

        for solicitacao in dados:
            idSolicitacao = html.escape(str(solicitacao["id"]), quote=True)
            htmlPagina += f'''
                    <tr>
                        <td>{self.escapar(solicitacao["id"])}</td>
                        <td>{self.escapar(solicitacao["sol_nome"])}</td>
                        <td>{self.escapar(solicitacao["sol_email"])}</td>
                        <td>{self.escapar(solicitacao["sol_disciplina"])}</td>
                        <td>{self.escapar(solicitacao["sol_conteudo"])}</td>
                        <td>{self.escapar(solicitacao["sol_data"])}</td>
                        <td>{self.escapar(solicitacao["sol_horario"])}</td>
                        <td>{self.escapar(solicitacao["sol_detalhes"])}</td>
                        <td>{self.escapar(solicitacao["usuario_id"])}</td>
                        <td class="acoes">
                            <a class="botao-alterar" href="/rotaalterarsolicitacao/?id={idSolicitacao}">Alterar</a>
                            <form action="{self.rota}excluirSolicitacao" method="post">
                                <input type="hidden" name="id" value="{idSolicitacao}">
                                <button class="botao-excluir" type="submit">Excluir</button>
                            </form>
                        </td>
                    </tr>
'''

        htmlPagina += '''
                </tbody>
            </table>
        </div>
    </main>
'''
        mensagens = {
            "alteracao": "Solicitação alterada com sucesso!",
            "exclusao": "Solicitação excluída com sucesso!",
        }
        if sucesso in mensagens:
            htmlPagina += f'<script>alert("{mensagens[sucesso]}");</script>'

        return htmlPagina + self.fimHtml()

    @cherrypy.expose()
    def excluirSolicitacao(self, id):
        if cherrypy.request.method != "POST":
            raise cherrypy.HTTPError(405, "Use o botão para excluir a solicitação.")

        idSolicitacao = self.converterId(id)
        if idSolicitacao is None:
            return self.mensagem("ID de solicitação inválido.")

        solicitacao = Solicitacao()
        solicitacao.set_id(idSolicitacao)
        if solicitacao.excluir() == 0:
            return self.mensagem("Não foi possível excluir a solicitação.")

        raise cherrypy.HTTPRedirect(self.rota + "?sucesso=exclusao")

    def inicioHtml(self, titulo):
        return f'''<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | {html.escape(titulo)}</title>
    <link rel="stylesheet" href="/Styles/style.css">
    <link rel="stylesheet" href="/Styles/solicitacoes.css">
</head>
<body>
{self.topo}'''

    @staticmethod
    def fimHtml():
        return '''<script src="https://kit.fontawesome.com/08621cdf64.js" crossorigin="anonymous"></script>
</body>
</html>'''

    def mensagem(self, texto):
        return (
            self.inicioHtml("Solicitações")
            + '<main class="conteudo-solicitacoes"><p>'
            + html.escape(texto)
            + f'</p><a class="botao-voltar" href="{self.rota}">Voltar</a></main>'
            + self.fimHtml()
        )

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
        return idSolicitacao if idSolicitacao > 0 else None
