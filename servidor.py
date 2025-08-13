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

    def recibir_mensaje(self,cliente_socket):
        mensaje = cliente_socket.reciv(1024) #intenta leer hasta 1024 bytes del socket
        if mensaje:
            texto=mensaje.decode("utf-8") #si hay mensaje lo decodifico de bytes a texto
            print(f"Mensaje recibido de {self.clientes[cliente_socket]}: {texto}") #lo muestro
            self.broadcast(texto,cliente_socket) # y le envio a todos los clientes
        else:
            self.desconectar(cliente_socket) #si el mensaje esta vacio elimino al cliente con desconectar

    def broadcast(self,mensaje,origen_socket):
        for cliente in self.clientes: #recorro todos los clientes
            if cliente != origen_socket: #si no es el que envio
                cliente.send(mensaje.uncode("utf-8")) #le manda el mensaje

    def desconectar(self,cliente_socket):
        self.selector.unregister(cliente_socket) #saco del selector
        cliente_socket.close() #cierro el socket
        del self.clientes[cliente_socket] #borro del diccionario

    def correr(self): 
      while True:
        eventos = self.selector.select(timeout=None)
        for key, _ in eventos:
            callback = key.data
            callback(key.fileobj)

