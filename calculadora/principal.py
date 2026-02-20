from modelo_calculadora import Calculadora
from modelo_numero import Numero
from modelo_Usuario import Usuario

#hacemos instancia del objeto
obj_calculadora= Calculadora("18/02/2026")
obj_numero1= Numero(5)
obj_numero2= Numero(10)
obj_usuario1= Usuario("lewis", "1091657639")
obj_usuario2=Usuario("danna", "2558795")

#llamamos los metodos
obj_calculadora.hacer_operacion(obj_numero1, obj_numero2, "suma")
obj_calculadora.guardar_registro(obj_numero1, obj_numero2, obj_usuario1 )


obj_calculadora.hacer_operacion(obj_numero1, obj_numero2, "resta")
obj_calculadora.guardar_registro(obj_numero1, obj_numero2, obj_usuario2 )
obj_calculadora.mostrar_registro()