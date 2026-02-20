from carro import Carro
from parqueadero import Parqueadero
from usuario import Usuario

# hacemos instancia del objeto
obj_carro1= Carro("KQP69H", "Motocicleta", "Morada")
obj_carro2= Carro("IMKB82B", "carro", "Azul")
obj_carro3= Carro("JPZ32I", "Camioneta", "Blanca")

obj_usuario1= Usuario("Lewis Navarro", "1091657639", "Visitante")
obj_usuario2= Usuario("Danna Navarro", "10789657639", "Visitante")
obj_usuario3= Usuario("Aura Serrano", "1095857639", "Visitante")

# primer usuario,carro
# estoy usando metodos SET para asignar valores
#llamando a los metodos del objeto parqueadero con los SET
obj_parqueadero= Parqueadero()
obj_parqueadero.set_fecha_entrada("25/18/23")
obj_parqueadero.set_hora_entrada("11:00 pm")
obj_parqueadero.set_hora_salida("3:00 Am")
obj_parqueadero.set_estado("parqueadero libre.....")
obj_parqueadero.set_puesto("3.")
texto= obj_parqueadero.armar_texto(obj_usuario1, obj_carro1)
obj_parqueadero.guardar_info(texto)

#segundo carro,usuario
obj_parqueadero.set_fecha_entrada("25/18/25")
obj_parqueadero.set_hora_entrada("12:00 pm")
obj_parqueadero.set_hora_salida("3:30 Am")
obj_parqueadero.set_estado("parqueadero ocupado.")
obj_parqueadero.set_puesto("17.")
texto2= obj_parqueadero.armar_texto(obj_usuario2, obj_carro2)
obj_parqueadero.guardar_info(texto2)

#segundo carro,usuario
obj_parqueadero.set_fecha_entrada("23/11/31")
obj_parqueadero.set_hora_entrada("9:00 pm")
obj_parqueadero.set_hora_salida("3:00 Am")
obj_parqueadero.set_estado("parqueadero libre.....")
obj_parqueadero.set_puesto("11.")
texto3= obj_parqueadero.armar_texto(obj_usuario3, obj_carro3)
obj_parqueadero.guardar_info(texto3)

obj_parqueadero.imprimir_info()