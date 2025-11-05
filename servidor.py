#....................crear clase servidor......................................

#clase servidor
class Servidor():
    
    def muestra_pagina(self, web):
         return(f"muestra la pagina{web}")
    
    def enviar_sujerencia(self, motivo):
        return(f"envuar sujerencia{motivo}")
    
    def enviar_datos_de_compra(self):
        return(f"enviar datos de compra")
    
    def enviar_datos_de_venta(self):
        return(f"enviar datos de venta")
    
#crear objetos
obj_servidor = Servidor()   
    
#crear metodo
dato_1 = obj_servidor.mostar_pagina("mostrar el sitio web")
dato_2 = obj_servidor.enviar_sujerencia("motivo")
dato_3 = obj_servidor.enviar_datos_de_compra()
dato_4 = obj_servidor.enviar_datos_de_venta()


               
    
    
    
        
    
