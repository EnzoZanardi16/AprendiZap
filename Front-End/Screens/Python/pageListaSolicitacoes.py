import html
import sqlite3

import cherrypy


BANCO = "../../../Back-End/AprendiZap.db"


class PaginaListaSolicitacoes:
    topo = open("../cabeçalho.html", encoding="utf-8").read()

    @cherrypy.expose()
    def index(self):
        conexao = sqlite3.connect(BANCO)
        try:
            cursor = conexao.cursor()
            cursor.execute("""
                SELECT id, sol_nome, sol_email, sol_disciplina, sol_conteudo,
                       sol_data, sol_horario, sol_detalhes, usuario_id
                FROM solicitacoes
                ORDER BY id
            """)
            solicitacoes = cursor.fetchall()
        finally:
            conexao.close()

        linhas = ""
        for solicitacao in solicitacoes:
            valores = "".join(
                "<td>" + (html.escape(str(valor)) if valor is not None else "") + "</td>"
                for valor in solicitacao
            )
            linhas += (
                "<tr>"
                + valores
                + '<td class="acoes">'
                + '<a href="#" class="alterar">Alterar</a>'
                + '<a href="#" class="excluir">Excluir</a>'
                + "</td></tr>"
            )

        if not linhas:
            linhas = '<tr><td colspan="10">Nenhuma solicitação cadastrada.</td></tr>'

        return self.topo + f'''<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AprendiZap | Solicitações</title>
    <link rel="stylesheet" href="/Styles/style.css">
    <style>
        .tabela-solicitacoes {{
            margin: 32px auto;
            max-width: 95%;
            overflow-x: auto;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
        }}
        th, td {{
            padding: 10px;
            border: 1px solid #ccc;
            text-align: left;
            vertical-align: top;
        }}
        th {{
            background: #00072C;
            color: white;
        }}
        .acoes {{
            white-space: nowrap;
        }}
        .acoes a {{
            margin-right: 8px;
        }}
    </style>
</head>
<body>
    <main class="tabela-solicitacoes">
        <h1>Solicitações de reforço</h1>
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
                {linhas}
            </tbody>
        </table>
    </main>
</body>
</html>'''
