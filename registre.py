class RegistreVentes:
    _instance = None


    def __new__(cls):
        if cls._instance is None:
            nouvelle = super().__new__(cls)
            nouvelle.init()
            cls._instance = nouvelle

    def init(self):
        self._ventes = []

    def enregistrer_vente(self,employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})


    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux


    def historique(self) -> list:
        return list(self._ventes)
