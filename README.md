# PFO 2: API REST con Flask y SQLite

Este proyecto implementa una API para gestión de usuarios y acceso a tareas, utilizando estándares de seguridad modernos.

## Ejecución
1. Instalar Flask: `python -m pip install flask`
2. Correr servidor: `python servidor.py`
3. Probar en: `http://localhost:5000/tareas`

## Evidencias de Funcionamiento

### 1. Panel de Bienvenida (Método GET)
Muestra la interfaz básica de acceso verificada desde el navegador.
![Panel de Tareas](capturas/1-bienvenida-navegador.png)

### 2. Registro y Autenticación (Método POST)
Pruebas de endpoints realizadas mediante Invoke-RestMethod.
![Registro de Usuario](capturas/2-registro-usuario.png)
![Login Exitoso](capturas/3-login-exitoso.png)

### 3. Persistencia y Seguridad (SQLite)
Vista de la base de datos donde se comprueba el almacenamiento del hash irreversible.
![Hash de Contraseña](capturas/4-base-de-datos-hash.png)

## Respuestas Conceptuales

### ¿Por qué hashear contraseñas?
* **Seguridad:** En caso de que la base de datos sea comprometida, las contraseñas reales no son visibles, ya que el hash es irreversible.
* **Privacidad:** Garantiza que ni siquiera los administradores del sistema conozcan las claves de los usuarios.

### Ventajas de SQLite en este proyecto
* **Portabilidad:** La base de datos es un archivo único (`database.db`), lo que facilita mover el proyecto sin configurar servidores externos.
* **Simplicidad:** Es ideal para el aprendizaje de SQL y el desarrollo de APIs ligeras sin sobrecarga de gestión.