#..........................crear clase usuario................................................

#clase usuario
class Usuario:
    def __init__(self, nombre, apellido, n_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.n_cuenta = n_cuenta                 #estos son los atributos de la clase usuario
        self.direccion = direccion 
        self.login = login
        self.password = password
        
        
    def enviar_sujerencia(self, reclamo):
        return(f"enviar sujerencia{reclamo}")

    def leer(self):
        return("leyendo")
    
    def comprar(self, producto):
        return(f"comprar{producto}")
    
    def vender(self, producto):
        return(f"vender {producto}")
    
    def realizar_reclamacion(self, motivo):
        return(f"realizar reclamacion {motivo}")
    
    
#crear objetos
obj_usuario = Usuario("Pepito, Perez, 109515, calle4N5, pepitoperes@gmai.com, password")

#crear metodos
dato_s = obj_usuario.enviar_sujerencia("mejorar la pagina")
dato_l = obj_usuario.leer("leido")
dato_c = obj_usuario.comprar("libro")
dato_v = obj_usuario.vender("libro")
dato_r = obj_usuario.reclamacion("se demora en entregar el libro")

