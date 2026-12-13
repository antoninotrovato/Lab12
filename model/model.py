import networkx as nx
from networkx.algorithms.threshold import shortest_path

from database.dao import DAO
class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self.DAO = DAO()
        self.rotte = None
        self.magazzini = self.DAO.get_magazzino()
        self.magazzini_map = {}
        for m in self.magazzini:
            self.magazzini_map[m.id] = m


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()
        self.rotte = self.DAO.get_rotte(year)
        for rotta in self.rotte:
            magazzino1 = self.magazzini_map[rotta.id_magazzino1]
            magazzino2 = self.magazzini_map[rotta.id_magazzino2]
            self.G.add_edge(magazzino1, magazzino2, weight=rotta.get_peso())
    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        peso_min = 100000
        peso_max = 0
        for m1,m2,peso in self.G.edges(data="weight"):
            if peso<peso_min:
                peso_min = peso
            if peso>peso_max:
                peso_max = peso
        return peso_min, peso_max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = 0
        maggiori = 0
        for m1,m2,peso in self.G.edges(data="weight"):
            if peso < soglia:
                minori +=1
            if peso > soglia:
                maggiori +=1
        return minori, maggiori
    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    # METODO 1 CON NETWORKX
    def ricerca_cammino_minimo(self,soglia):

        G_filtrato = nx.Graph()
        for m1,m2,peso in self.G.edges(data="weight"):
            if peso >soglia:
                G_filtrato.add_edge(m1,m2,weight=peso)
        best_path = []
        best_peso = float("inf")
        # Calcolo tutti i cammini minimi pesati tra tutte le coppie
        for source, paths in nx.all_pairs_dijkstra_path(G_filtrato, weight="weight"):
            for target, path in paths.items():
                if len(path) >= 3:
                    peso_tot = nx.path_weight(G_filtrato, path, weight="weight")
                    if peso_tot < best_peso:
                        best_peso = peso_tot
                        best_path = path
        return best_path
    #METODO 2 RICORSIVO
    def ricerca_cammino_minimo_ricorsivo(self, soglia):
        self._best_path = []
        self._best_peso = 100000000

        for nodo in self.G.nodes():
            self._ricorsione([nodo], 0.0, soglia)
        return self._best_path

    def _ricorsione(self, parziale, peso_corrente, soglia):
        # 1. Aggiorno l'ottimo se il cammino ha almeno 2 archi (3 nodi)
        if len(parziale) >= 3 and peso_corrente < self._best_peso:
            self._best_peso = peso_corrente
            self._best_path = list(parziale)
        if peso_corrente >= self._best_peso:
            return

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            peso_arco = self.G[ultimo][vicino]["weight"]
            if peso_arco > soglia and vicino not in parziale:
                parziale.append(vicino)
                self._ricorsione(parziale, peso_corrente + peso_arco, soglia)
                parziale.pop()  # backtracking