import copy

import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._lista_nodi = []
        self._grafo = nx.DiGraph()
        self._archi = []


    def popola_nodi(self, n_voli):
        if len(self._lista_nodi) == 0:
            self._lista_nodi = DAO.get_nodi(n_voli)


    def crea_grafo(self, n_voli):
        self._grafo.clear()
        self._lista_nodi.clear()

        self.popola_nodi(n_voli)

        self._grafo.add_nodes_from(self._lista_nodi)

        self._archi = DAO.get_archi()

        for arco in self._archi:
            if arco.S1 in self._grafo.nodes and arco.S2 in self._grafo.nodes:
                self._grafo.add_edge(arco.S1, arco.S2, weight=arco.num_voli)


    def get_successori(self, stato_selezionato):
        successori = []
        for stato in self._grafo.successors(stato_selezionato):
            successori.append((stato, self._grafo[stato_selezionato][stato]["weight"]))
        return successori




    def calcola_percorso_massimo(self, nodo_sorgente, lunghezza):
        parziale = [nodo_sorgente]

        self._percorso_massimo = []
        self._peso_massimo = -1


        self.ricorsione(lunghezza, parziale, nodo_sorgente)
        return self._percorso_massimo, self._peso_massimo


    def ricorsione(self, lunghezza, parziale, nodo_sorgente):
        if len(parziale) == lunghezza:
            if self._grafo.has_edge(parziale[-1], nodo_sorgente):
                peso = self.calcola_peso_percorso(parziale) + self._grafo[parziale[-1]][nodo_sorgente]["weight"]
                if peso > self._peso_massimo:
                    self._peso_massimo = peso
                    self._percorso_massimo = copy.deepcopy(parziale)
            return

        for vicino in self._grafo.successors(parziale[-1]):
            if vicino not in parziale:
                parziale.append(vicino)
                self.ricorsione(lunghezza, parziale, nodo_sorgente)
                parziale.pop()



    def calcola_peso_percorso(self, percorso):
        peso_totale = 0
        for i in range(len(percorso) - 1):
            u = percorso[i]
            v = percorso[i + 1]
            peso_totale += self._grafo[u][v]['weight']
        return peso_totale






