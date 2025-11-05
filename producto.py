#clase producto
class producto:
    def __init__(self, precio, titulo, autor, editorial, año_de_edicion, preferencia):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_de_edicion = año_de_edicion
        self.preferencia = preferencia
        
        
    def vender(self):
        return(f"vender")
        
    def comprar(self):
        return(f"comprar")
        
    def ver_catalogo(self):
        return(f"ver catalogo")
    
#crear objeto
obj_producto = producto

#crear metodo        
dato_1 = obj_producto.vender()
dato_2 = obj_producto.comprar()
dato_3 = obj_producto.ver_catalogo()

