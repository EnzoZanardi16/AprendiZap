from bancoSolicitacoes import BancoSolicitacoes


class Solicitacao:
    def __init__(self):
        self.__id = 0
        self.__nome = ""
        self.__email = ""
        self.__disciplina = ""
        self.__conteudo = ""
        self.__data = ""
        self.__horario = ""
        self.__detalhes = ""
        self.__usuario_id = 0
        self.__banco = BancoSolicitacoes()

    def set_id(self, valor):
        self.__id = int(valor)

    def set_nome(self, valor):
        self.__nome = valor

    def set_email(self, valor):
        self.__email = valor

    def set_disciplina(self, valor):
        self.__disciplina = valor

    def set_conteudo(self, valor):
        self.__conteudo = valor

    def set_data(self, valor):
        self.__data = valor

    def set_horario(self, valor):
        self.__horario = valor

    def set_detalhes(self, valor):
        self.__detalhes = valor

    def set_usuario_id(self, valor):
        self.__usuario_id = int(valor)

    def get_id(self):
        return self.__id

    def obterSolicitacoes(self):
        sql = """
            SELECT id, sol_nome, sol_email, sol_disciplina, sol_conteudo,
                   sol_data, sol_horario, sol_detalhes, usuario_id
            FROM solicitacoes
            ORDER BY id
        """
        return self.__banco.executarSelect(sql)

    def obterSolicitacao(self, idSolicitacao):
        sql = """
            SELECT id, sol_nome, sol_email, sol_disciplina, sol_conteudo,
                   sol_data, sol_horario, sol_detalhes, usuario_id
            FROM solicitacoes
            WHERE id = ?
        """
        return self.__banco.executarSelect(sql, (idSolicitacao,))

    def gravar(self):
        sql = """
            INSERT INTO solicitacoes (
                sol_nome, sol_email, sol_disciplina, sol_conteudo,
                sol_data, sol_horario, sol_detalhes, usuario_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        parametros = (
            self.__nome,
            self.__email,
            self.__disciplina,
            self.__conteudo,
            self.__data,
            self.__horario,
            self.__detalhes,
            self.__usuario_id,
        )
        return self.__banco.executarInsertUpdateDelete(sql, parametros)

    def excluir(self):
        sql = "DELETE FROM solicitacoes WHERE id = ?"
        return self.__banco.executarInsertUpdateDelete(sql, (self.__id,))

    def alterar(self):
        sql = """
            UPDATE solicitacoes
            SET sol_nome = ?, sol_email = ?, sol_disciplina = ?,
                sol_conteudo = ?, sol_data = ?, sol_horario = ?,
                sol_detalhes = ?
            WHERE id = ?
        """
        parametros = (
            self.__nome,
            self.__email,
            self.__disciplina,
            self.__conteudo,
            self.__data,
            self.__horario,
            self.__detalhes,
            self.__id,
        )
        return self.__banco.executarInsertUpdateDelete(sql, parametros)
