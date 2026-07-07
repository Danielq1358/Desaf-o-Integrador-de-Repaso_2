# Sistema de Gestión de Usuarios con Inicio de Sesión

Este proyecto es una aplicación de consola en Python desarrollada bajo el paradigma de **Programación Orientada a Objetos (POO)** e integrada con una base de datos **MySQL**. El sistema implementa un control de acceso basado en roles (RBAC), diferenciando entre usuarios administradores (`ADMIN`) y usuarios comunes (`USER`).

## 🚀 Tecnologías Utilizadas

*   **Lenguaje:** Python 3.14+
*   **Base de Datos:** MySQL (a través de XAMPP / phpMyAdmin)
*   **Librería de Conexión:** PyMySQL 1.2.0
*   **Seguridad:** Getpass (Librería nativa para enmascaramiento de contraseñas)

---

## 🛠️ Instrucciones de Instalación y Ejecución

Sigue estos pasos para poner en marcha la aplicación en tu entorno local:

### 1. Clonar el repositorio u organizar los archivos
Descarga o clona este repositorio en tu máquina local dentro de una carpeta de trabajo.

### 2. Instalar las dependencias
Abre la terminal de tu sistema o de VS Code y ejecuta el siguiente comando para instalar el conector de MySQL:

```bash
pip install pymysql