import csv
from pathlib import Path

CAMINHO_FAVORITOS = Path(__file__).parent / "favoritos.csv"
COLUNAS_FAVORITOS = ["id", "nome", "nota", "comentario"]


def ajustar_nota(nota):
    """Deixa a nota sempre entre 1 e 5."""
    nota = int(nota)
    if nota < 1:
        return 1
    if nota > 5:
        return 5
    return nota


class Favorito:
    """Carro favoritado, com nota e comentário."""

    def __init__(self, id_carro, nome, nota=3, comentario=""):
        self.id_carro = int(id_carro)
        self.nome = nome
        self.nota = ajustar_nota(nota)
        self.comentario = comentario.strip()

    def atualizar(self, nota, comentario):
        self.nota = ajustar_nota(nota)
        self.comentario = comentario.strip()

    def estrelas(self):
        """Ex.: nota 3 -> ★★★☆☆"""
        return "★" * self.nota + "☆" * (5 - self.nota)

    def para_linha(self):
        """Dicionário no formato do csv, pra gravar no arquivo."""
        return {
            "id": self.id_carro,
            "nome": self.nome,
            "nota": self.nota,
            "comentario": self.comentario,
        }

    def __str__(self):
        texto = f"{self.nome} {self.estrelas()}"
        if self.comentario != "":
            texto = texto + f" - {self.comentario}"
        return texto


def ler_favoritos():
    """Lê o favoritos.csv e devolve um dicionário {id: Favorito}."""
    favoritos = {}
    try:
        with open(CAMINHO_FAVORITOS, "r", encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                favorito = Favorito(linha["id"], linha["nome"], linha["nota"], linha["comentario"])
                favoritos[favorito.id_carro] = favorito
    except FileNotFoundError:
        # primeira vez rodando, o arquivo ainda não existe
        favoritos = {}
    return favoritos


def salvar_favoritos(favoritos):
    """Grava todos os favoritos no arquivo (o "w" cria o arquivo se não existir)."""
    with open(CAMINHO_FAVORITOS, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=COLUNAS_FAVORITOS, lineterminator="\n")
        escritor.writeheader()
        for favorito in favoritos.values():
            escritor.writerow(favorito.para_linha())


def adicionar_favorito(favoritos, carro, nota, comentario):
    favoritos[carro["id"]] = Favorito(carro["id"], carro["nome"], nota, comentario)
    salvar_favoritos(favoritos)


def atualizar_favorito(favoritos, id_carro, nota, comentario):
    if id_carro in favoritos:
        favoritos[id_carro].atualizar(nota, comentario)
        salvar_favoritos(favoritos)


def remover_favorito(favoritos, id_carro):
    if id_carro in favoritos:
        del favoritos[id_carro]
        salvar_favoritos(favoritos)
