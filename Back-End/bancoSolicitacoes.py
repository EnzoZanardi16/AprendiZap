import sqlite3


class BancoSolicitacoes:
    def __init__(self):
        self.__caminho = "../../../Back-End/AprendiZap.db"

    def executarInsertUpdateDelete(self, sql, parametros=()):
        conexao = sqlite3.connect(self.__caminho)
        try:
            cursor = conexao.cursor()
            cursor.execute(sql, parametros)
            linhasAfetadas = cursor.rowcount
            conexao.commit()
        except sqlite3.Error:
            conexao.close()
            raise
        conexao.close()
        return linhasAfetadas

    def executarSelect(self, sql, parametros=()):
        conexao = sqlite3.connect(self.__caminho)
        conexao.row_factory = sqlite3.Row
        try:
            cursor = conexao.cursor()
            cursor.execute(sql, parametros)
            dados = cursor.fetchall()
        except sqlite3.Error:
            conexao.close()
            raise
        conexao.close()
        return dados
