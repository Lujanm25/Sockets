import socket
import threading
import sys

class ClienteChat:
    def __init__(self, ip, puerto):
        self.usuario = input("Ingresá tu nombre de usuario: ").strip()
        if not self.usuario:
            print(" El nombre de usuario no puede estar vacío.")
            sys.exit(1)

        self.socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.socket_cliente.connect((ip, puerto))
            print(f"Conectado al servidor {ip}:{puerto}")
        except ConnectionRefusedError:
            print("No se pudo conectar al servidor. ¿Está corriendo?")
            sys.exit(1)

    def enviar_mensaje(self):
        while True:
            texto = input()
            if texto == "/salir":
                print(" Cerrando conexión...")
                self.socket_cliente.close()
                sys.exit(0)
            if texto:
                mensaje_formateado = f"[@{self.usuario}]: {texto}"
                try:
                    self.socket_cliente.send(mensaje_formateado.encode("utf-8"))
                except Exception as e:
                    print(f"Error al enviar mensaje: {e}")
                    sys.exit(1)

    def recibir_mensaje(self):
        while True:
            try:
                mensaje = self.socket_cliente.recv(1024)
                if mensaje:
                    print("\n" + mensaje.decode("utf-8"))
                    print("> ", end="", flush=True)
                else:
                    print("\nServidor desconectado.")
                    self.socket_cliente.close()
                    sys.exit(0)
            except:
                continue

    def correr(self):
        print("Cliente iniciado. Escribí tu mensaje y presioná Enter para enviarlo.")
        print("Escribí '/salir' para cerrar la conexión.\n")

        # Creo dos hilos: uno para enviar y otro para recibir
        hilo_envio = threading.Thread(target=self.enviar_mensaje)
        hilo_recepcion = threading.Thread(target=self.recibir_mensaje)

        hilo_envio.daemon = True
        hilo_recepcion.daemon = True

        hilo_envio.start()
        hilo_recepcion.start()

        # Mantengo el programa vivo
        hilo_envio.join()
        hilo_recepcion.join()

cliente = ClienteChat("127.0.0.1", 5000)
cliente.correr()


