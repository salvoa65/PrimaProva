#librerie necessarie
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.uic import loadUi


class Contatore:
    #Classe Contatore.
    def __init__(self):
        self.valore = 0

    def incrementa(self):
        self.valore += 1

    def decrementa(self):
        self.valore -= 1

    def reset(self):
        self.valore = 0


class ContatoreApp(QMainWindow):
    #Classe interfaccia grafica per gestire il Contatore.
    def __init__(self):
        super(ContatoreApp, self).__init__()
        loadUi('contatore.ui', self)

        # Instanzia il contatore-creazione oggetto contatore da classe Contatore
        self.contatore = Contatore()

        # Connetti i pulsanti alle funzioni
        self.btnpiu.clicked.connect(self.incrementa_contatore)
        self.btnmeno.clicked.connect(self.decrementa_contatore)
        self.btnreset.clicked.connect(self.reset_contatore)

        # Mostra il valore iniziale
        self.visualizza()

    def visualizza(self):
        #Aggiorna il valore dell'etichetta.
        self.lblcontatore.setText(str(self.contatore.valore))

    def incrementa_contatore(self):
        #Incrementa il valore del contatore.
        self.contatore.incrementa()
        self.visualizza()

    def decrementa_contatore(self):
        #Decrementa il valore del contatore.
        self.contatore.decrementa()
        self.visualizza()

    def reset_contatore(self):
        #Resetta il contatore a zero.
        self.contatore.reset()
        self.visualizza()

#programma principale: main
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ContatoreApp()
    window.show()
    sys.exit(app.exec_())