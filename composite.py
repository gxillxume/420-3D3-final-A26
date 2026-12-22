from composant import ComposantVentes

class Composite(ComposantVentes):
    def __init__(self, nom):
        super().__init__(nom)
        self._enfants: list[ComposantVentes] = []
    def ajouter(self, e: ComposantVentes) -> None:
        self._enfants.append(e)

    def ventes_totales(self) -> float:
        total = 0.0
        for e in self._enfants:
            total += e.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for e in self._enfants:
            count += e.nombre_transactions()
        return count

    