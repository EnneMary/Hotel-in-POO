from abc import ABC, abstractmethod


class Entidade(ABC):

    def __init__(self, id=None):
        self.id = id

    def __eq__(self, outra):
        if not isinstance(outra, Entidade):
            return NotImplemented

        if type(self) != type(outra):
            return False

        if self.id is None or outra.id is None:
            return self is outra

        return self.id == outra.id

    def __lt__(self, outra):
        if not isinstance(outra, Entidade) or type(self) != type(outra):
            return NotImplemented

        if self.id is None or outra.id is None:
            return False

        return self.id < outra.id

    def __le__(self, outra):
        if not isinstance(outra, Entidade) or type(self) != type(outra):
            return NotImplemented

        if self.id is None or outra.id is None:
            return self is outra

        return self.id <= outra.id

    def __gt__(self, outra):
        if not isinstance(outra, Entidade) or type(self) != type(outra):
            return NotImplemented

        if self.id is None or outra.id is None:
            return False

        return self.id > outra.id

    def __ge__(self, outra):
        if not isinstance(outra, Entidade) or type(self) != type(outra):
            return NotImplemented

        if self.id is None or outra.id is None:
            return self is outra

        return self.id >= outra.id

    def __hash__(self):
        return hash((type(self), self.id))

    @abstractmethod
    def __str__(self) -> str:
        pass