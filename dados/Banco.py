from typing import TypeVar
from dados.entidadeDAO import EntidadeDAO
from dados.persistence_exception import PersistenceException
from modelo.entidade import Entidade
from modelo.hospede import Hospede
from modelo.quarto import Quarto
from modelo.reserva import Reserva

E = TypeVar("E", bound=Entidade)


class Banco:
    _instancia: "Banco | None" = None
    _daos: dict[type[Entidade], EntidadeDAO] = {}

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._inicializar_daos()
        return cls._instancia

    def _inicializar_daos(self) -> None:
        if not self._daos:
            self._daos = {
                Hospede: EntidadeDAO(Hospede, "hospedes.txt"),
                Quarto: EntidadeDAO(Quarto, "quartos.txt"),
                Reserva: EntidadeDAO(Reserva, "reservas.txt"),
            }

    @classmethod
    def obter_dao(cls, classe: type[E]) -> EntidadeDAO[E]:
        banco = cls()
        if classe not in banco._daos:
            raise PersistenceException(
                f"Nenhuma EntidadeDAO registrada para {classe.__name__}."
            )
        return banco._daos[classe]

    @property
    def hospedes(self) -> EntidadeDAO[Hospede]:
        return self.obter_dao(Hospede)

    @property
    def quartos(self) -> EntidadeDAO[Quarto]:
        return self.obter_dao(Quarto)

    @property
    def reservas(self) -> EntidadeDAO[Reserva]:
        return self.obter_dao(Reserva)