class Calculadora:
    def __init__(self,fecha):
        self.fecha= fecha
        self.tipo_operacion= ""
        self.resultado= ""
        self.texto_tabla=""

    def get_tipo_operacion(self):
        return self.tipo_operacion

    def get_fecha(self):
        return self.fecha
    
    def get_resultado(self):
        return self.resultado
    
    def get_texto_tabla(self):
        return self.texto_tabla
    
    def get_tipo_operacion(self):
        return self.tipo_operacion
    
    def set_resultado(self, nuevo_resultado):
        self.resultado= nuevo_resultado
    
    def set_tipo_operacion(self, nueva_operacion):
        self.tipo_operacion= nueva_operacion

    def set_fecha(self, nueva_fecha):
        self.fecha= nueva_fecha
    
    def set_texto_tabla(self, nuevo_texto_tabla):
        self.texto_tabla=nuevo_texto_tabla

    def calcular_suma(self, num1, num2):
        suma= num1.get_numero() + num2.get_numero()
        return suma
        
    def calcular_resta(self, num1, num2):
        resta= num1.get_numero() - num2.get_numero()
        return resta

    def clarcular_multiplicacion(self, num1, num2):
        multiplicacion= num1.get_numero() * num2.get_numero()
        return multiplicacion
    
    def calcular_division(self,num1,num2):
        division= num1.get_numero() / num2.get_numero()
        return division
    
    #creamos el metodo donde se va hacer la operacion
    def hacer_operacion(self,num1,num2, tipo_operacion):
        # Guardamos que operacion es
        self.set_tipo_operacion(tipo_operacion)#Esa línea solo sirve para que la calculadora recuerde qué operación hizo.
        # Decimos que hacer segun el tipo de operacion
        if tipo_operacion == "suma":
            resultado= self.calcular_suma(num1,num2)
        
        elif tipo_operacion == "resta":
            resultado= self.calcular_resta(num1,num2)

        elif tipo_operacion == "division":
            resultado= self.calcular_division(num1,num2)

        elif tipo_operacion == "multiplicacion":
            resultado= self.clarcular_multiplicacion(num1,num2)

        else:
            resultado= "la operacion no es valida...."
    
        self.set_resultado(resultado)
        
        return resultado

    def guardar_registro(self, num1, num2, usuario):
        self.texto_tabla+= f"usuario: {usuario.get_nombre()} | cedula: {usuario.get_cedula()} | fecha: {self.get_fecha()} | operacion: {self.get_tipo_operacion()} | numero1: {num1.get_numero()} | numero2: {num2.get_numero()} | resultado: {self.get_resultado()} \n \n" 

    def mostrar_registro(self):
        print(self.texto_tabla)
