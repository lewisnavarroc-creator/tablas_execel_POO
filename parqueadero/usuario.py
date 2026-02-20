class Usuario:
    def __init__(self,nombre, cedula, tipo_usuario):
        self.nombre= nombre
        self.cedula= cedula
        self.tipo_usuario= tipo_usuario

    # hacemos encapsulamiento
    def get_nombre(self):
        return self.nombre
    
    def get_cedula(self):
        return self.cedula
    
    def get_tipo_usuario(self):
        return self.tipo_usuario
    
    def set_nombre(self, nuevo_nombre):
        self.nombre= nuevo_nombre

    def set_cedula(self, nueva_cedula):
        self.cedula= nueva_cedula

    def set_tipo_usuario(self, nuevo_tipo_usuario):
        self.tipo_usuario= nuevo_tipo_usuario

    def imprimir_info(self):
        print(f"nombre: {self.nombre}\n - cedula: {self.cedula}\n - tipo de usuario: {self.tipo_usuario}")