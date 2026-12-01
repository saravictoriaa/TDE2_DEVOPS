
class TaskService:

    MAX_TITULO = 200

    @staticmethod
    def normalizar_titulo(titulo: str) -> str:
        """
        Remove espaços desnecessários do título
        e organiza os espaços entre as palavras.
        """

        if not isinstance(titulo, str):
            raise ValueError("O título deve ser um texto.")

        return " ".join(titulo.split())

    @staticmethod
    def validar_titulo(titulo: str) -> str:
        """
        Valida se o título está preenchido
        e respeita o limite de 200 caracteres.
        """

        titulo = TaskService.normalizar_titulo(titulo)

        if not titulo:
            raise ValueError("O título não pode estar vazio.")

        if len(titulo) > TaskService.MAX_TITULO:
            raise ValueError(
                "O título não pode ultrapassar 200 caracteres."
            )

        return titulo

    @staticmethod
    def validar_estado_conclusao(concluida: bool) -> bool:
        """
        Verifica se o estado de conclusão
        recebeu um valor booleano válido.
        """

        if not isinstance(concluida, bool):
            raise ValueError(
                "O estado de conclusão deve ser verdadeiro ou falso."
            )

        return concluida
