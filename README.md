# TP: Chat Básico Cliente-Servidor con Sockets y Base de Datos

## Descripción

Este trabajo práctico consiste en la implementación de un sistema de chat básico usando sockets en Python y una base de datos SQLite para registrar los mensajes enviados por los clientes al servidor.

## Objetivos

- Configurar un servidor de sockets en Python
- Permitir que múltiples clientes envíen mensajes al servidor.
- Guardar cada mensaje en una base de datos SQLite.
- Enviar una confirmación al cliente por cada mensaje recibido.
- Aplicar buenas prácticas de modularización, comentarios claros y manejo de errores.

## Archivos

- client_socket.py
- server_socket.py
- mensajes.db
- README.md

## Cómo Ejecutar

1. Cloná o descargá el proyecto.
2. Abrí dos terminales (una para el servidor, otra para el cliente).

### Ejecutar el Servidor:

En la terminal, ejecutá:

python server_socket.py

El servidor comenzará a escuchar conexiones en localhost:5000.

### Ejecutar el Cliente:

En otra terminal, ejecutá:

python client_socket.py

Ingresá el mensajes. El cliente enviará el mensaje al servidor y mostrará la respuesta con el timestamp. Escribí éxito para finalizar la sesión.

## Tecnologías Utilizadas

Python 3

socket: para comunicación Cliente-Servidor

sqlite3: para almacenamiento de mensajes

datetime: para timestamp

## Consideraciones de Prueba

El servidor debe iniciarse antes que el cliente.

Si se intenta ejecutar otro servidor en el mismo puerto, se captura el error.

Los mensajes se almacenan en mensajes.db.
