import subprocess
import os

def ejecutar_comando(comando):
    #Aqui se ejecuta el comando de OpenSSL utilizando subprocess y se captura la salida
    try:
        resultado = subprocess.run(comando, shell=True, check=True, capture_output=True, text=True)
        return resultado.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar el comando: {e.stderr}")
        return None

def borrar_archivo_temporal(ruta="../archivos_ejemplo/Temporales"):
    #Verifico que la ruta exista antes de intentar borrar los archivos temporales, para evitar errores si la carpeta no existe
    if not os.path.exists(ruta):
        return
    
    #Borro todos los archivos dentro de la carpeta de temporales para evitar acumulación de archivos innecesarios
    for archivo in os.listdir(ruta):
        archivo_path = os.path.join(ruta, archivo)
        if os.path.isfile(archivo_path):
            os.remove(archivo_path)

def cifrar_mensaje_rsa(mensaje, clave_publica):
    #Verifico si el mensaje es un archivo, ademas válido antes de intentar cifrarlo
    if mensaje.lower().endswith((".txt", ".bin", ".pem")):
        if os.path.exists(mensaje):
            pass
        else:
            #Se intento pasar una ruta de archivo que no existe
            print(f"El archivo '{mensaje}' no fue encontrado. Por favor, ingrese un mensaje válido o un archivo existente.")
            return
    else:
        #Si el mensaje no es un archivo, se asume que es un texto plano y se guarda temporalmente en un archivo
        mensaje_temp = "../archivos_ejemplo/Temporales/mensaje_temp.txt"
        with open(mensaje_temp, "w") as f:
            f.write(mensaje)
        mensaje = mensaje_temp
    
    #Verifico si la clave pública existe antes de intentar cifrar el mensaje
    if os.path.exists(clave_publica):
        pass
    else:
        #Se intento pasar una ruta de clave pública que no existe
        print(f"La clave pública '{clave_publica}' no fue encontrada. Por favor, ingrese una ruta de clave válida.")
        return
    
    archivo = "mensaje_cifrado.bin"
    carpeta = "../archivos_ejemplo/Cifrados"

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
    
    ruta = os.path.join(carpeta, archivo)
    comando = f"openssl pkeyutl -encrypt -pubin -inkey {clave_publica} -in {mensaje} -out {ruta}"
    ejecutar_comando(comando)
    print(f"Mensaje cifrado guardado en {ruta}.")

def descifrar_mensaje_rsa(mensaje_cifrado, clave_privada, contraseña):
    #Verifico si la ruta del archivo cifrado existe antes de intentar descifrarlo
    if os.path.exists(mensaje_cifrado):
        pass
    else:
        #Se intento pasar una ruta de archivo cifrado que no existe
        print(f"El archivo cifrado '{mensaje_cifrado}' no fue encontrado. Por favor, ingrese una ruta de archivo cifrado existente.")
        return
    
    #Verifico si la clave privada existe antes de intentar descifrar el mensaje
    if os.path.exists(clave_privada):
        pass
    else:
        #Se intento pasar una ruta de clave privada que no existe
        print(f"La clave privada '{clave_privada}' no fue encontrada. Por favor, ingrese una ruta de clave válida.")
        return
    
    ruta = "../archivos_ejemplo/Temporales/mensaje_descifrado.txt"
    comando = f"openssl pkeyutl -decrypt -inkey {clave_privada} -in {mensaje_cifrado} -out {ruta} -passin pass:{contraseña}"
    
    mensaje_descifrado = ejecutar_comando(comando)
    if mensaje_descifrado is None:
        print("No se pudo descifrar el mensaje. Por favor, revise los archivos y las claves proporcionadas.")
        return
    # Leemos el archivo que acabamos de crear para mostrarlo
    with open(ruta, "r") as f:
        print(f"Mensaje descifrado: {f.read()}")
    
def generar_hash(mensaje, algoritmo):
    #Verifico si el mensaje es un archivo, ademas válido antes de intentar generar el hash
    if mensaje.lower().endswith((".txt", ".bin", ".pem")):
        if os.path.exists(mensaje):
            pass
        else:
            #Se intento pasar una ruta de archivo que no existe
            print(f"El archivo '{mensaje}' no fue encontrado. Por favor, ingrese un mensaje válido o un archivo existente.")
            return
    else:
        #Si el mensaje no es un archivo, se asume que es un texto plano y se guarda temporalmente en un archivo
        mensaje_temp = "../archivos_ejemplo/Temporales/mensaje_temp.txt"
        with open(mensaje_temp, "w") as f:
            f.write(mensaje)
        mensaje = mensaje_temp
    
    if algoritmo.lower() not in ["md5", "sha256"]:
        print("Algoritmo no válido. Por favor, seleccione 'MD5' o 'SHA256'.")
        return
    
    carpeta = "../archivos_ejemplo/Hashes"
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    if algoritmo.lower() == "md5":
        archivo = "hash.md5"

    else:            
        archivo = "hash.sha256"
    
    ruta = os.path.join(carpeta, archivo)
    comando = f"openssl dgst -{algoritmo} -out {ruta} {mensaje}"
    hash_resultado = ejecutar_comando(comando)

    if hash_resultado is not None:
        with open(ruta, "r") as f:
            hash_completo = f.read()
            hash_valor = hash_completo.split("= ")[1].strip()
            print(f"Hash ({algoritmo}): {hash_valor}")
    else:
        print("No se pudo generar el hash. Por favor, revise el mensaje proporcionado.")
    
def generar_clave_privada_rsa(nombre_archivo, contraseña):
    #Aseguro que el nombre del archivo termine con .pem, si no es así, se le agrega la extensión
    if nombre_archivo.lower().endswith(".pem"):
        pass
    else:
        nombre_archivo += ".pem"
    
    #Verfico que la carpeta para guardar las claves exista, si no es así, se crea
    if not os.path.exists("../archivos_ejemplo/Claves"):
        os.makedirs("../archivos_ejemplo/Claves")

    ruta = os.path.join("../archivos_ejemplo/Claves", nombre_archivo)
    #Verifico si el archivo ya existe para evitar sobrescribirlo accidentalmente
    if os.path.exists(ruta):
        print(f"El archivo '{nombre_archivo}' ya existe. Por favor, elija un nombre diferente.")
        return

    comando = f"openssl genpkey -algorithm RSA -out {ruta} -aes256 -pass pass:{contraseña}"
    resultado = ejecutar_comando(comando)
    if resultado is not None:
        print(f"Clave privada RSA generada y guardada en '{ruta}'.")
        return ruta
    else:
        print("No se pudo generar la clave privada. Por favor, revise los datos proporcionados.")

def generar_CSR(pais, provincia, localidad, organizacion, nombre_comun, clave_privada, contraseña):
    #Asegurarse que la ruta exista antes de intentar generar la solicitud de certificado
    if os.path.exists(clave_privada):
        pass
    else:
        print(f"Hubo un error al encontrar la clave privada '{clave_privada}'. Por favor, intente nuevamente.")
        return
    
    carpeta = "../archivos_ejemplo/Temporales"
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
    
    archivo_csr = "solicitud_certificado_csr.pem"
    ruta_crs = os.path.join(carpeta, archivo_csr)
    subject = f"/C={pais}/ST={provincia}/L={localidad}/O={organizacion}/CN={nombre_comun}"

    comando = f"openssl req -new -key {clave_privada} -out {ruta_crs} -sha256 -subj {subject} -passin pass:{contraseña}"
    resultado = ejecutar_comando(comando)
    if resultado is not None:
        print(f"Solicitud de certificado (CSR) generada y guardada en '{ruta_crs}'.")
        return ruta_crs
    else:
        print("No se pudo generar la solicitud de certificado. Por favor, revise los datos proporcionados.")

def generar_certificado_autofirmado(ruta_crs, clave_privada, contraseña, nombre_archivo_certificado):
    #Asegurarse que el nombre del archivo del certificado termine con .pem, si no es así, se le agrega la extensión
    if not nombre_archivo_certificado.lower().endswith(".pem"):
        nombre_archivo_certificado += ".pem"
    
    #Verificar que la ruta de la solicitud de certificado exista antes de intentar generar el certificado
    if os.path.exists(ruta_crs):
        pass
    else:
        print(f"Hubo un error al encontrar la solicitud de certificado '{ruta_crs}'. Por favor, intente nuevamente.")
        return
    
    #Verificar que la ruta de la clave privada exista antes de intentar generar el certificado
    if os.path.exists(clave_privada):
        pass
    else:
        print(f"Hubo un error al encontrar la clave privada '{clave_privada}'. Por favor, intente nuevamente.")
        return
    
    carpeta = "../archivos_ejemplo/Certificados"
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
    
    ruta_certificado = os.path.join(carpeta, nombre_archivo_certificado)
    ruta_ext = "../archivos_ejemplo/Temporales/openssl_extfile.txt"
    if not os.path.exists("../archivos_ejemplo/Temporales"):
        os.makedirs("../archivos_ejemplo/Temporales")
    
    with open(ruta_ext, "w") as f:
            f.write("subjectAltName=DNS:ejemplo.com")

    comando = f"openssl x509 -req -days 365 -in {ruta_crs} -signkey {clave_privada} -out {ruta_certificado} -extfile {ruta_ext} -passin pass:{contraseña}"
    resultado = ejecutar_comando(comando)

    #Verifico si el comando se ejecutó correctamente antes de informar al usuario sobre la generación del certificado
    if resultado is not None:
        print(f"Certificado digital autofirmado generado y guardado en '{ruta_certificado}'.")
        return ruta_certificado
    else:
        print("No se pudo generar el certificado digital. Por favor, revise los datos proporcionados.")

def calcular_hash_binario(ruta_archivo, algoritmo = "sha256"):
    #Verifico que la ruta del archivo exista antes de intentar calcular el hash
    if os.path.exists(ruta_archivo):
        pass
    else:
        print(f"El archivo '{ruta_archivo}' no fue encontrado. Por favor, ingrese una ruta de archivo existente.")
        return
    
    ruta_hash = "../archivos_ejemplo/Hashes/hash_binario.hash"

    comando = f"openssl dgst -{algoritmo} -binary -out {ruta_hash} {ruta_archivo}"
    hash_resultado = ejecutar_comando(comando)
    if hash_resultado is not None:
        return ruta_hash
    else:
        print("No se pudo calcular el hash. Por favor, revise la ruta del archivo proporcionada.")

def firmar_hash(clave_privada, ruta_hash, contraseña):
    #Verifico que la ruta del hash exista antes de intentar firmarlo
    if os.path.exists(ruta_hash):
        pass
    else:
        print(f"El archivo de hash '{ruta_hash}' no fue encontrado. Por favor intente nuevamente.")
        return
    
    #Verifico que la clave privada exista antes de intentar firmar el hash
    if os.path.exists(clave_privada):
        pass
    else:
        print(f"La clave privada '{clave_privada}' no fue encontrada. Por favor intente nuevamente.")
        return
    
    ruta_firma = "../archivos_ejemplo/Firmas/firma.bin"
    carpeta = "../archivos_ejemplo/Firmas"
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    comando = f"openssl pkeyutl -sign -inkey {clave_privada} -in {ruta_hash} -out {ruta_firma} -pkeyopt digest:sha256 -passin pass:{contraseña}"
    resultado = ejecutar_comando(comando)
    if resultado is not None:
        print(f"Hash firmado digitalmente y guardado en '{ruta_firma}'.")
        return ruta_firma
    else:
        print("No se pudo firmar el hash. Por favor, revise los datos proporcionados.")

def extraer_clave_publica_certificado(ruta_certificado):
    #Verifico que la ruta del certificado exista antes de intentar extraer la clave pública
    if os.path.exists(ruta_certificado):
        pass
    else:
        print(f"El certificado '{ruta_certificado}' no fue encontrado. Por favor intente nuevamente.")
        return
    
    ruta_clave_publica = "../archivos_ejemplo/Claves/clave_publica.pem"
    #Verifico que la carpeta para guardar las claves exista, si no es así, se crea
    if not os.path.exists("../archivos_ejemplo/Claves"):
        os.makedirs("../archivos_ejemplo/Claves")
    
    comando = f"openssl x509 -pubkey -in {ruta_certificado} -out {ruta_clave_publica} -noout"
    resultado = ejecutar_comando(comando)
    #Verifico si el comando se ejecutó correctamente antes de informar al usuario sobre la extracción de la clave pública
    if resultado is not None:
        print(f"Clave pública extraída del certificado y guardada en '{ruta_clave_publica}'.")
        return ruta_clave_publica
    else:
        print("No se pudo extraer la clave pública. Por favor, revise la ruta del certificado proporcionada.")

def verificar_firma(clave_publica, ruta_hash, ruta_firma):
    #Verifico que la clave pública exista antes de intentar verificar la firma
    if os.path.exists(clave_publica):
        pass
    else:
        print(f"La clave pública '{clave_publica}' no fue encontrada. Por favor intente nuevamente.")
        return
    
    #Verifico que la ruta del hash exista antes de intentar verificar la firma
    if os.path.exists(ruta_hash):
        pass
    else:
        print(f"El archivo de hash '{ruta_hash}' no fue encontrado. Por favor intente nuevamente.")
        return
    
    #Verifico que la ruta de la firma exista antes de intentar verificarla
    if os.path.exists(ruta_firma):
        pass
    else:
        print(f"El archivo de firma '{ruta_firma}' no fue encontrado. Por favor intente nuevamente.")
        return
    
    comando = f"openssl pkeyutl -verify -pubin -inkey {clave_publica} -in {ruta_hash} -sigfile {ruta_firma} -pkeyopt digest:sha256"
    resultado = ejecutar_comando(comando)
    #Verifico si el comando se ejecutó correctamente antes de informar al usuario sobre la verificación de la firma
    if resultado is not None:
        print("La firma es válida. El hash coincide con la firma utilizando la clave pública proporcionada.")
    else:
        print("La firma no es válida. El hash no coincide con la firma utilizando la clave pública proporcionada.")

def alterar_mensaje(ruta_mensaje):
    #Verifico que la ruta del mensaje exista antes de intentar alterarlo
    if os.path.exists(ruta_mensaje):
        pass
    else:
        print(f"El archivo '{ruta_mensaje}' no fue encontrado. Por favor intente nuevamente.")
        return
    
    with open(ruta_mensaje, "r") as f:
        contenido = f.read()
    
    #Verifico que el contenido del mensaje no esté vacío antes de intentar alterarlo
    if not contenido.strip():
        print(f"El archivo '{ruta_mensaje}' está vacío. No se puede alterar un mensaje sin contenido.")
        return
    contenido_alterado = contenido + " - Mensaje alterado"
    
    #vuelvo a escribir el mensaje alterado en el mismo archivo para simular la alteración del mensaje original
    with open(ruta_mensaje, "w") as f:
        f.write(contenido_alterado)
    
    