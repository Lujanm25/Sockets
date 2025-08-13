# 🗨️ Chat en Tiempo Real con Sockets

Este proyecto es un chat en tiempo real desarrollado con **Python**, usando solo **sockets y threading/selectores**.  
No hay frameworks mágicos ni librerías externas para manejar la comunicación, todo es puro TCP/IP y Python básico.

---

## 🚀 Objetivo

Crear una app de chat funcional, donde múltiples clientes puedan conectarse a un servidor y enviarse mensajes entre ellos, con manejo de desconexiones y broadcast automático.

---

## 📌 Funcionalidades

- Servidor que acepta **varios clientes** al mismo tiempo usando **selectors**.
- Cada cliente puede enviar y recibir mensajes en tiempo real.
- Mensajes enviados se **retransmiten a todos los clientes** conectados (broadcast).
- Manejo de desconexiones inesperadas y errores de red.
- Comandos simples como `/salir` para desconectar el cliente.

---

## 🛠️ Tecnologías usadas

- **Python 3**
- **Sockets TCP/IP**
- **Selectors** para manejar múltiples clientes sin bloquear el servidor.
- **Threading** en el cliente para enviar y recibir mensajes simultáneamente.

---

## 📂 Estructura del proyecto

chat/
│
├── cliente.py # cliente que se conecta al servidor
├── servidor.py # servidor que maneja conexiones y broadcast
└── README.md # este archivo

yaml
Copiar
Editar

---

## 📖 Cómo usar

### 1️⃣ Iniciar el servidor

```bash
python servidor.py
El servidor escuchará en 127.0.0.1:5000 (por defecto) y esperará conexiones de los clientes, retransmitiendo los mensajes automáticamente.

2️⃣ Conectarse como cliente
bash
Copiar
Editar
python cliente.py
Se pedirá tu nombre de usuario.

Podés escribir mensajes y presionar Enter para enviarlos.

Para salir, escribí /salir.

🧠 Cómo funciona
Servidor

Crea un socket TCP/IP y lo registra en un selector.

Acepta clientes nuevos y los agrega a un diccionario.

Escucha mensajes de cada cliente y los reenvía a todos los demás.

Maneja desconexiones y errores para no colapsar.

Cliente

Crea un socket y se conecta al servidor.

Tiene dos hilos: uno para enviar mensajes y otro para recibirlos.

Permite que el usuario escriba y vea mensajes simultáneamente.

✅ Qué aprendí con este proyecto
Aprendí a manejar concurrencia con hilos y selectors.

Aprendí a usar sockets TCP/IP para comunicación en tiempo real.

Aprendí a implementar broadcast entre múltiples clientes.

Aprendí a manejar desconexiones inesperadas y errores de red sin que la app crashee.

💡 Ideas a futuro (bonus)
Agregar salas de chat o chats privados.

Soporte para historial de mensajes.

Interfaz gráfica simple con tkinter o similar.

Reconexión automática si el servidor cae temporalmente.