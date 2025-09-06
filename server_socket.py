import socket
import threading
import sqlite3
import datetime


HOST = 'localhost'
PORT = 5000

# Inicialización del socket

def inicializar_socket():
    try:
        # Crear socket TCP/IP
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.bind((HOST, PORT))  # Asociar socket al puerto
        servidor.listen()  # Escuchar conexiones entrantes
        print(f"[INFO] Servidor escuchando en {HOST}:{PORT}")
        return servidor
    except OSError as e:
        print(f"[ERROR] No se pudo iniciar el servidor: {e}")
        exit(1)

# Inicializar y verificar base de datos SQLite

def inicializar_db():
    try:
        conn = sqlite3.connect("mensajes.db")  # Conexión a la DB
        cursor = conn.cursor()
        # Crear tabla si no existe
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()
        print("[INFO] Base de datos inicializada correctamente.")
    except sqlite3.Error as e:
        print(f"[ERROR] No se pudo acceder a la base de datos: {e}")
        exit(1)


    # Guardar mensaje en la base de datos

def guardar_mensaje(contenido, fecha_envio, ip_cliente):
    try:
        conn = sqlite3.connect("mensajes.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
            VALUES (?, ?, ?)
        """, (contenido, fecha_envio, ip_cliente))
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"[ERROR] Error al guardar mensaje: {e}")

# Aceptar conexiones entrantes y recibir mensajes de clientes

def manejar_conexiones(servidor):
    while True:
        print("[INFO] Esperando conexión...")
        conn, addr = servidor.accept()
        print(f"[INFO] Conexión establecida desde {addr}")
        with conn:
            while True:
                try:
                    data = conn.recv(1024).decode("utf-8")
                    if not data:
                        break

                    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    guardar_mensaje(data, timestamp, addr[0])
                    respuesta = f"Mensaje recibido: {timestamp}"
                    print(f"[DEBUG] Mensaje recibido: {data}")
                    print(f"[DEBUG] Enviando al cliente: {respuesta}")     
                    conn.sendall(respuesta.encode("utf-8"))

                except Exception as e:
                    print(f"[ERROR] Error al recibir datos: {e}")
                    break


# Punto de entrada del script

def main():
    inicializar_db()
    servidor = inicializar_socket()
    manejar_conexiones(servidor)


if __name__ == "__main__":
    main()
