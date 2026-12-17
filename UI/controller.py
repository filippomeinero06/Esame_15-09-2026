import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        n_voli = self._view.txtNumVoliMinimo.value

        try:
            n_voli = int(n_voli)

            if n_voli <= 0:
                self._view.show_alert("Inserire un numero maggiore di zero")
                return

            self._model.crea_grafo(n_voli)

            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {len(self._model._grafo.nodes)} nodi, {len(self._model._grafo.edges)} archi"))


            self._view.ddStatoPartenza.disabled = False
            self._view.btnStatiRaggiungibili.disabled = False
            self._view.txtNumStati.disabled = False
            self._view.btnCercaItinerario.disabled = False

            self._view.ddStatoPartenza.options.clear()
            for stato in self._model._grafo.nodes:
                self._view.ddStatoPartenza.options.append(ft.dropdown.Option(text=stato))

            self._view.update_page()
        except ValueError:
            self._view.show_alert("Inserire un valore numerico per il numero minimo di voli")
            return

    def handle_statiRaggiungibili(self, e):
        stato_selezionato = self._view.ddStatoPartenza.value

        if not stato_selezionato:
            self._view.show_alert("Prima selezionare uno stato")
            return

        successori = self._model.get_successori(stato_selezionato)

        successori_ordinati = sorted(successori, key=lambda s: s[1], reverse=True)

        self._view.txt_result.controls.append(ft.Text(f"Stati raggiungibili da {stato_selezionato}:"))
        for stato, num_voli in successori_ordinati:
            self._view.txt_result.controls.append(ft.Text(f"{stato} - {num_voli} voli"))

        self._view.update_page()


    def handle_cerca_itinerario(self, e):
        stato_selezionato = self._view.ddStatoPartenza.value
        k = self._view.txtNumStati.value

        if not stato_selezionato:
            self._view.show_alert("Prima selezionare uno stato")
            return

        try:
            k = int(k)
        except ValueError:
            self._view.show_alert("Inserire un valore numerico per il numero di Stati")
            return

        if k < 3 or k > 6 or k > len(self._model._grafo.nodes):
            self._view.show_alert(f"Il valore deve essere tra 3 e 6 e non può superare {len(self._model._grafo.nodes)}")
            return

        percorso_massimo, peso_massimo = self._model.calcola_percorso_massimo(stato_selezionato, k)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Itinerario circolare migliore:"))

        if peso_massimo == -1:
            self._view.txt_result.controls.append(ft.Text("Non è stato trovato alcun itinerario"))
            self._view.update_page()
            return

        for i in range(len(percorso_massimo)-1):
            self._view.txt_result.controls.append(ft.Text(f"{percorso_massimo[i]} -> {percorso_massimo[i+1]}: {self._model._grafo[percorso_massimo[i]][percorso_massimo[i+1]]['weight']} voli"))

        self._view.txt_result.controls.append(ft.Text(f"{percorso_massimo[-1]} -> {stato_selezionato}: {self._model._grafo[percorso_massimo[-1]][stato_selezionato]['weight']} voli"))

        self._view.txt_result.controls.append(ft.Text(f"Punteggio complessivo: {peso_massimo}"))

        self._view.update_page()


