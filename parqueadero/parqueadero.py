class Parqueadero:
    def __init__(self):
        self.puesto= ""
        self.fecha_entrada= ""
        self.hora_entrada= ""  # el acumulador debe de ser atributo de la clase
        self.hora_salida= ""   # se crean vacios porque aun no sabemos los datos 
        self.estado= ""            # se asignan con SET             
        self.texto_tabla = "" # este atributo es un acumulador, Sirve para guardar todos los registros uno debajo del otro.

    # hacemos encapsulamiento
    def get_puesto(self):   
        return self.puesto
    
    def get_fecha_entrada(self):
        return self.fecha_entrada
    
    def get_hora_entrada(self):
        return self.hora_entrada
    
    def get_hora_salida(self):
        return self.hora_salida
    
    def get_estado(self):
        return self.estado
    
    def set_puesto(self, nuevo_puesto):
        self.puesto= nuevo_puesto

    def set_fecha_entrada(self, nueva_fecha_entrada):
        self.fecha_entrada= nueva_fecha_entrada

    def set_hora_entrada(self, nueva_hora_entrada):
        self.hora_entrada= nueva_hora_entrada

    def set_hora_salida(self, nueva_hora_salida):
        self.hora_salida= nueva_hora_salida

    def set_estado(self, nuevo_estado):
        self.estado= nuevo_estado

    def armar_texto(self,obj_usuaurio, obj_carro):
        info= f"nombre del usuario: {obj_usuaurio.get_nombre()} | cedula del usuario: {obj_usuaurio.get_cedula()} | placa del vehiculo: {obj_carro.get_placa()} | tipo de carro: {obj_carro.get_tipo_carro()} | colo del carro: {obj_carro.get_color()}  | puesto del vehiculo: {self.get_puesto()} | fecha de entrada: {self.get_fecha_entrada()} | hora de entrada: {self.get_hora_entrada()} | hora de salida: {self.get_hora_salida()} | estado del parqueadero: {self.get_estado()}"
        return info
    
    def guardar_info(self,info):
        self.texto_tabla+= info + "\n" "\n"   # "+=" significa: Sumar y guardar

    def imprimir_info(self):
        print(self.texto_tabla)
