# Herramienta de Criptografía OpenSSL - Python

Este proyecto es una interfaz de línea de comandos (CLI) desarrollada en Python que actúa como un "wrapper" (envoltorio) para la herramienta estándar de **OpenSSL**. Su objetivo es facilitar la ejecución de operaciones criptográficas complejas a través de un menú interactivo, automatizando la gestión de archivos, claves y parámetros sin necesidad de introducir extensos comandos en la terminal.

## 🚀 Características Principales

El programa abstrae y simplifica las siguientes operaciones criptográficas:

* **Cifrado y Descifrado Asimétrico (RSA):** Permite cifrar mensajes o archivos de texto utilizando una clave pública y descifrarlos de forma segura mediante una clave privada protegida por contraseña.
* **Generación de Hashes:** Calcula el resumen criptográfico de mensajes o archivos utilizando algoritmos estándar (`MD5` o `SHA-256`).
* **Gestión de Certificados (PKI):**
    * Generación de claves privadas RSA cifradas (AES-256).
    * Creación de Solicitudes de Firma de Certificado (CSR).
    * Emisión de Certificados Digitales Autofirmados (X.509) válidos por 365 días.
* **Firmas Digitales:** Crea firmas digitales a partir del cálculo de un hash binario del documento y su posterior cifrado con la clave privada del autor.
* **Verificación e Integridad:**
    * Comprueba la validez de una firma digital extrayendo la clave pública de un certificado.
    * Incluye un módulo de simulación de manipulación de datos (alteración de mensajes) para demostrar visualmente cómo la verificación de firmas detecta cambios no autorizados.

## 📋 Requisitos Previos

Para ejecutar este proyecto correctamente, el sistema debe cumplir con los siguientes requisitos:

1.  **Python 3.6+**: Instalado y configurado en el sistema.
2.  **OpenSSL**: Debe estar instalado y accesible globalmente desde el `PATH` del sistema (puedes verificarlo ejecutando `openssl version` en tu terminal).
3.  **Permisos de Escritura**: El script requiere permisos para crear directorios y escribir archivos temporales/permanentes en la ruta relativa.

## 📁 Estructura del Proyecto

El código fuente se divide en dos componentes principales y genera de forma dinámica un árbol de directorios para la gestión de archivos:

```text
📁 Proyecto/
│
├── 📄 menu.py                # Interfaz de usuario (CLI) y lógica de navegación.
├── 📄 openssl_wrapper.py     # Lógica central: ejecución de comandos OpenSSL vía subprocess.
│
└── 📁 archivos_ejemplo/      # (Generado automáticamente durante la ejecución)
    ├── 📁 Certificados/      # Almacena los certificados X.509 (.pem)
    ├── 📁 Cifrados/          # Almacena los mensajes/archivos cifrados (.bin)
    ├── 📁 Claves/            # Almacena claves privadas y públicas (.pem)
    ├── 📁 Firmas/            # Almacena las firmas digitales resultantes (.bin)
    ├── 📁 Hashes/            # Almacena los resúmenes calculados (.md5, .sha256, .hash)
```

### Descripción de Componentes
* **menu.py: Es el punto de entrada de la aplicación. Gestiona la captura segura de contraseñas (usando la librería getpass), solicita las rutas de los archivos y llama a las funciones correspondientes del wrapper.

* **openssl_wrapper.py: Contiene la implementación técnica. Utiliza el módulo subprocess de Python para inyectar comandos directamente en OpenSSL (pkeyutl, dgst, genpkey, req, x509). Incluye manejo de errores básicos, limpieza de archivos temporales (borrar_archivo_temporal) y validación de existencia de rutas (os.path.exists).

## 🛠️ Instalación y Uso
1. **Clonar o descargar el código: Ubica los archivos menu.py y openssl_wrapper.py en el mismo directorio dentro de tu entorno de desarrollo.

2. **Ejecutar la aplicación: Abre tu terminal (ya sea la local o la de tu VS Code) y ejecuta:
```bash
python menu.py
```

3. **Navegación: Sigue las instrucciones en pantalla. Se te presentará un menú numerado del 1 al 7. Ingresa el número correspondiente a la acción que deseas realizar.

## ⚠️ Notas de Seguridad y Limitaciones
* **Entorno Educativo: Este proyecto está diseñado para fines educativos y de demostración técnica de conceptos criptográficos.

* **Manejo de Contraseñas: Aunque se utiliza getpass para enmascarar el input de contraseñas, los comandos de OpenSSL son pasados al shell. En entornos de producción altamente estrictos, pasar contraseñas vía argumentos CLI (-passin pass:) puede dejar rastros en el historial de procesos del sistema operativo.

* **Limpieza: El script cuenta con la función borrar_archivo_temporal() que limpia activamente el directorio de archivos residuales, protegiendo las versiones en texto plano procesadas durante el cifrado.