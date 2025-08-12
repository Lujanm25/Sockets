import socket 

class ServidorChat:
    def __init__(self, ip, puerto):
       #creo el socket
       self.socket_servidor =  socket.socket(socket.AF_INET, socket.SOCK_STREAM)
       #asocio a un puerto y ip 
       self.socket_servidor.bind(("localhost", 8000))

         # empiezo a escuchar conexiones
       self.socket_servidor.listen(1)  # máximo 1 cliente por ahora
       print(f" Servidor escuchando en {ip}:{puerto}")
    

    def aceptar_cliente(self):
        print("Esperando cliente")
        cliente_socket, cliente_direccion = self.socket_servidor.accept()
        print(f"Cliente conectado desde {cliente_direccion}")
        return cliente_socket

    def recibir_mensajes(self,cliente_socket):
        #por cada cliente conectado, intento recibir un mensaje
        # si llega algo lo muestro o reenvio a todos
        mensaje = cliente_socket.recv(1024).decode()
        print(f"Mnesaje recibido: {mensaje}")

    def cerrar_cliente(self):
        #cierro el socket del cliente y lo saco de la lista
        self.socket_servidor.close()
        print("Servidor desconectado")


if __name__ == "__main__":
    servidor = ServidorChat("127.0.0.1", 5000)
    cliente = servidor.aceptar_cliente()
    servidor.recibir_mensaje(cliente)
    servidor.cerrar()