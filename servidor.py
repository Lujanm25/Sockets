import socket
import selectors 

class Servidor:
    def __init__(self,ip,puerto):
        #creo el socket TCP IPv4 
        self.socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        #pongo en modo no bloqueante para usar selectors 
        self.socket_servidor.setblocking(False)
        #asocio el socket a una ip  y puerto
        self.socket_servidor.bind((ip,puerto))
        #empiezo a escuchar las conexiones entrantes 
        self.socket_servidor.listen()
        #creo un selector para manejar varios sockets sin hiloos 
        self.selector = selectors.DefaultSelector()
        #registro el socket del servidor para EVENT_READ para asociarlo a aceptar_cliente
        self.selector.register(self.socket_servidor, selectors.EVENT_READ, self.aceptar_cliente) 
        #creo un diccionario vacio para agregar a los clientes conectados
        self.clientes = {}

        print(f"Servidor escuchando en {ip}:{puerto}")

    def aceptar_cliente(self,socket_servidor):
        #acepto la conexion entrande 
        cliente_socket, direccion = socket_servidor.accept()
        #pongo al cliente en modo no bloqueante
        cliente_socket.setblocking(False)
        #guardo al cliente en el diccionario
        self.clientes[cliente_socket] = direccion 
        #registro el socket del cliente en el selector y cuando el cliente envie algo ejecuto el metodo
        self.selector.register(cliente_socket,selectors.EVENT_READ,self.recibir_mensaje)