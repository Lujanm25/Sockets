import socket
import threading
import sys

class ClienteChat:
    def __init__(self, ip, puerto):
        # pido el nombre de usuario al iniciar
        self.usuario = input("Ingresá tu nombre de usuario: ").strip()
        if not self.usuario:
            print(" el nombre de usuario no puede estar vacío.")
            sys.exit(1)

        # creo el socket tcp ipv4
        self.socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            # intento conectar al servidor
            self.socket_cliente.connect((ip, puerto))
            print(f"conectado al servidor {ip}:{puerto}")
        except ConnectionRefusedError:
            # si no se puede conectar cierro el programa
            print("no se pudo conectar al servidor. ¿está corriendo?")
            sys.exit(1)

    def enviar_mensaje(self):
        # bucle infinito para enviar mensajes al servidor
        while True:
            texto = input()
            if texto == "/salir":
                # si el usuario quiere salir, cierro la conexion y termino
                print(" cerrando conexión...")
                self.socket_cliente.close()
                sys.exit(0)
            if texto:
                # formateo el mensaje con el nombre de usuario
                mensaje_formateado = f"[@{self.usuario}]: {texto}"
                try:
                    # envio el mensaje al servidor
                    self.socket_cliente.send(mensaje_formateado.encode("utf-8"))
                except Exception as e:
                    # si hay error cierro el programa
                    print(f"error al enviar mensaje: {e}")
                    sys.exit(1)

    def recibir_mensaje(self):
        # bucle infinito para recibir mensajes del servidor
        while True:
            try:
                mensaje = self.socket_cliente.recv(1024)
                if mensaje:
                    # muestro el mensaje recibido en pantalla
                    print("\n" + mensaje.decode("utf-8"))
                    print("> ", end="", flush=True)  # para que el input quede listo
                else:
                    # si el servidor se desconecta, cierro el cliente
                    print("\nservidor desconectado.")
                    self.socket_cliente.close()
                    sys.exit(0)
            except:
                # ignoro errores momentaneos y sigo recibiendo
                continue

    def correr(self):
        # mensaje inicial de instrucciones
        print("cliente iniciado. escribí tu mensaje y presioná enter para enviarlo.")
        print("escribí '/salir' para cerrar la conexión.\n")

        # creo dos hilos: uno para enviar y otro para recibir
        hilo_envio = threading.Thread(target=self.enviar_mensaje)
        hilo_recepcion = threading.Thread(target=self.recibir_mensaje)

        # pongo los hilos como daemon para que cierren si se termina el programa
        hilo_envio.daemon = True
        hilo_recepcion.daemon = True

        # inicio los hilos
        hilo_envio.start()
        hilo_recepcion.start()

        # mantengo el programa vivo esperando a que los hilos terminen
        hilo_envio.join()
        hilo_recepcion.join()

# creo el cliente y lo inicio
cliente = ClienteChat("127.0.0.1", 5000)
cliente.correr()


