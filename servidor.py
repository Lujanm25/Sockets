import socket
import selectors 

class Servidor:
    def __init__(self, ip, puerto):
        # creo el socket TCP IPv4 
        self.socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # pongo en modo no bloqueante para usar selectors 
        self.socket_servidor.setblocking(False)
        # asocio el socket a una ip y puerto
        self.socket_servidor.bind((ip, puerto))
        # empiezo a escuchar las conexiones entrantes 
        self.socket_servidor.listen()
        # creo un selector para manejar varios sockets sin hilos 
        self.selector = selectors.DefaultSelector()
        # registro el socket del servidor para EVENT_READ para asociarlo a aceptar_cliente
        self.selector.register(self.socket_servidor, selectors.EVENT_READ, self.aceptar_cliente) 
        # creo un diccionario vacío para agregar a los clientes conectados
        self.clientes = {}

        print(f"Servidor escuchando en {ip}:{puerto}")

    def aceptar_cliente(self, socket_servidor):
        # acepto la conexión entrante 
        cliente_socket, direccion = socket_servidor.accept()
        # pongo al cliente en modo no bloqueante
        cliente_socket.setblocking(False)
        # guardo al cliente en el diccionario
        self.clientes[cliente_socket] = direccion 
        # registro el socket del cliente en el selector y cuando el cliente envíe algo ejecuto el método
        self.selector.register(cliente_socket, selectors.EVENT_READ, self.recibir_mensaje)

    def recibir_mensaje(self, cliente_socket):
        try:
            mensaje = cliente_socket.recv(1024)  # intenta leer hasta 1024 bytes del socket
            if mensaje:
                texto = mensaje.decode("utf-8")  # si hay mensaje lo decodifico de bytes a texto
                print(f"Mensaje recibido de {self.clientes[cliente_socket]}: {texto}")  # lo muestro
                self.broadcast(texto, cliente_socket)  # y lo envío a todos los clientes
            else:
                self.desconectar(cliente_socket)  # si el mensaje está vacío elimino al cliente con desconectar
        except ConnectionResetError:
            print(f" Cliente {self.clientes.get(cliente_socket)} se desconectó .")
            self.desconectar(cliente_socket)
        except Exception as e:
            print(f" Error inesperado al recibir mensaje: {e}")
            self.desconectar(cliente_socket)

    def broadcast(self, mensaje, origen_socket):
        for cliente in list(self.clientes):  # recorro todos los clientes
            if cliente != origen_socket:  # si no es el que envió
                try:
                    cliente.send(mensaje.encode("utf-8"))  # le mando el mensaje
                except Exception as e:
                    print(f" Error al enviar a {self.clientes.get(cliente)}: {e}")
                    self.desconectar(cliente)

    def desconectar(self, cliente_socket):
        self.selector.unregister(cliente_socket)  # saco del selector
        cliente_socket.close()  # cierro el socket
        del self.clientes[cliente_socket]  # borro del diccionario

    def correr(self):
    # bucle principal del servidor, se ejecuta siempre
     while True:
        # espero eventos en los sockets registrados (con timeout none espera indefinidamente)
        eventos = self.selector.select(timeout=None)
        # recorro todos los eventos que ocurrieron
        for key, _ in eventos:
            # obtengo la funcion asociada al socket (callback)
            callback = key.data
            # llamo a la funcion pasando el socket que generó el evento
            callback(key.fileobj)

servidor = Servidor("127.0.0.1", 5000)
servidor.correr()
