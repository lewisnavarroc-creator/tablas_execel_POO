class Numero:
    def __init__(self, numero):
        self.numero= numero

    #hacer encapsulamiento
    def get_numero(self):
        return self.numero
    
    def set_numero(self, nuevo_numero):
        self.numero= nuevo_numero

    def mostrar_info(self):
        print(f"numeros: {self.numero}")