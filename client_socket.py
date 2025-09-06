import socket

HOST = 'localhost'
PORT = 5000

def main():
    try:
        # Crear socket TCP/IP
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORT))  # Conectarse al servidor
        print("[INFO] Conectado al servidor.")

        while True:
            mensaje = input("Escribí un mensaje (o 'éxito' para salir): ")
            if mensaje.lower() == 'éxito':
                break

            cliente.sendall(mensaje.encode("utf-8"))  # Enviar mensaje
            respuesta = cliente.recv(1024).decode("utf-8")  # Esperar respuesta
            print(f"[SERVIDOR] {respuesta}")

        cliente.close()
        print("[INFO] Conexión cerrada.")

    except ConnectionRefusedError:
        print("[ERROR] No se pudo conectar al servidor. ¿Está ejecutándose?")
    except Exception as e:
        print(f"[ERROR] Error en el cliente: {e}")


if __name__ == "__main__":
    main()
