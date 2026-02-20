class Carro:
    def __init__(self, placa, tipo_carro, color):
        self.placa= placa
        self.tipo_carro= tipo_carro
        self.color= color  

    # hacemos encapsulamiento
    def get_placa(self):
        return self.placa
    
    def get_tipo_carro(self):
        return self.tipo_carro
    
    def get_color(self):
        return self.color
    
    def set_placa(self, nueva_placa):
        self.placa= nueva_placa

    def set_color(self, nuevo_color):
        self.color= nuevo_color

    def set_tipo_carro(self, nuevo_tipo_carro):
        self.tipo_carro= nuevo_tipo_carro

    def mostrar__info(self):
        print(f"placa: {self.placa}\n tipo de carro: {self.tipo_carro}\n color: {self.color}")
    
