import os
from typing import Generic, TypeVar
from modelo.entidade import Entidade
from modelo.hospede import Hospede
from modelo.quarto import Quarto
from modelo.reserva import Reserva
from dados.persistence_exception import PersistenceException

E = TypeVar("E", bound=Entidade)


class EntidadeDAO(Generic[E]):
    def __init__(self, classe: type[E], arquivo: str):
        self.classe: type[E] = classe
        self.arquivo: str = arquivo
        self.entidades: set[E] = set()
        self.recuperar()

    def _gerar_id(self) -> int:
        ids_existentes = [ent.id for ent in self.entidades if ent.id is not None]
        if not ids_existentes:
            return 1
        return max(ids_existentes) + 1

    def salvar(self, entidade: E) -> None:
        if not isinstance(entidade, self.classe):
            raise PersistenceException( operacao="salvar", problema=f"objeto incompatível com {self.classe.__name__}", valor=entidade)
        if entidade in self.entidades:
            raise PersistenceException(operacao="salvar",problema="entidade já existe no conjunto", valor=entidade)

        if entidade.id is not None:
            if any(item.id == entidade.id for item in self.entidades):
                raise PersistenceException(operacao="salvar",problema="já existe uma entidade com esse id ou objeto no conjunto", valor=entidade)
        else:
            entidade.id = self._gerar_id()
        self.entidades.add(entidade)
        try:
            self.persistir()
        except Exception as erro:
            self.entidades.discard(entidade)
            raise PersistenceException( operacao="salvar", problema=f"erro ao persistir entidade: {erro}", valor=entidade) from erro

    def atualizar(self, entidade: E) -> None:
        if not isinstance(entidade, self.classe) or entidade.id is None:
            raise PersistenceException(operacao="atualizar", problema="entidade inválida ou sem id para atualização", valor=entidade)

        existente = next((item for item in self.entidades if item.id == entidade.id), None)
        if existente is None:
            raise PersistenceException(operacao="atualizar", problema="não existe entidade com o id informado", valor=entidade)
        self.entidades.remove(existente)
        self.entidades.add(entidade)
        try:
            self.persistir()
        except Exception as erro:
            self.entidades.discard(entidade)
            self.entidades.add(existente)
            raise PersistenceException(operacao="atualizar", problema=f"erro ao atualizar no arquivo: {erro}",valor=entidade ) from erro

    def apagar(self, id_busca) -> E:
        existente = next((item for item in self.entidades if item.id == id_busca), None)
        if existente is None:
            raise PersistenceException(operacao="apagar", problema="não existe entidade com o id informado para remoção", valor=id_busca)
        self.entidades.remove(existente)
        try:
            self.persistir()
        except Exception as erro:
            self.entidades.add(existente)
            raise PersistenceException(operacao="apagar",problema=f"erro ao remover do arquivo: {erro}",valor=id_busca) from erro

        return existente

    def buscar(self, id_busca) -> E:
        existente = next((item for item in self.entidades if item.id == id_busca), None)
        if existente is None:
            raise PersistenceException(operacao="carregar um", problema="não foi encontrada entidade com o id informado",valor=id_busca)
        return existente

    def carregar(self) -> list[E]:
        if not self.entidades:
            raise PersistenceException(operacao="carregar todos", problema="não há entidades cadastradas no conjunto",valor=None)
        return sorted(self.entidades, key=lambda entidade: entidade.id)

    def persistir(self) -> None:
        try:
            with open(self.arquivo, "w", encoding="utf-8") as arquivo:
                if self.classe is Hospede:
                    for h in sorted(self.entidades, key=lambda item: item.id):
                        arquivo.write(
                            f"HOSPEDE;{h.id};{h.nome};{h.cpf};{h.idade}\n"
                        )
                elif self.classe is Quarto:
                    for quarto in sorted(self.entidades, key=lambda item: item.id):
                        arquivo.write(
                            f"QUARTO;{quarto.id};{quarto.numero};{quarto.tipo};{quarto.preco};{quarto.ocupado}\n"
                        )
                elif self.classe is Reserva:
                    for reserva in sorted(self.entidades, key=lambda item: item.id):
                        itens = [
                            f"{item.id_hospede},{item.numero_quarto},{item.dias}"
                            for item in reserva.itemreserva
                        ]
                        itens_txt = "|".join(itens) if itens else "SEM_ITENS"
                        arquivo.write(f"RESERVA;{reserva.id};{itens_txt}\n")
        except OSError as erro:
            raise PersistenceException(operacao="persistir", problema=f"falha ao gravar arquivo '{self.arquivo}': {erro}", valor=None) from erro

    def recuperar(self) -> None:
        if not os.path.exists(self.arquivo):
            return

        self.entidades.clear()
        try:
            with open(self.arquivo, "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    linha = linha.strip()
                    if not linha:
                        continue
                    dados = linha.split(";")

                    if self.classe is Hospede:
                        if len(dados) < 5:
                            continue
                        id_hospede = int(dados[1])
                        if any(h.id == id_hospede for h in self.entidades):
                            continue
                        h = Hospede(id_hospede, str(dados[2]), str(dados[3]), int(dados[4]))
                        self.entidades.add(h)

                    elif self.classe is Quarto:
                        if len(dados) < 6:
                            continue
                        id_quarto = int(dados[1])
                        if any(q.id == id_quarto for q in self.entidades):
                            continue
                        numero = int(dados[2])
                        tipo_quarto = str(dados[3])
                        preco_atual = float(dados[4])
                        ocupado_atual = dados[5] == "True"
                        q = Quarto(
                            id_quarto=id_quarto,
                            numero=numero,
                            tipo=tipo_quarto,
                            preco=preco_atual,
                            ocupado=ocupado_atual,
                        )
                        self.entidades.add(q)

                    elif self.classe is Reserva:
                        if len(dados) < 3:
                            continue
                        id_reserva = int(dados[1])
                        if any(r.id == id_reserva for r in self.entidades):
                            continue
                        itens_txt = dados[2]
                        reserva_obj = Reserva(id_reserva)
                        if itens_txt != "SEM_ITENS":
                            for par in itens_txt.split("|"):
                                partes = par.split(",")
                                if len(partes) != 3:
                                    continue
                                reserva_obj.adicionarQuarto(
                                    int(partes[0]), int(partes[1]), int(partes[2])
                                )
                        self.entidades.add(reserva_obj)
        except (OSError, ValueError) as erro:
            raise PersistenceException(operacao="carregar todos",problema=f"falha ao recuperar arquivo '{self.arquivo}': {erro}", valor=None) from erro