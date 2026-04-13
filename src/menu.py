import os
import sys
import getpass
import openssl_wrapper

def mostrar_menu():
    #Aqui se muestra el menu de opciones al usuario
    print("\n" + "="*55)
    print("Herramienta de Criptografía OpenSSL - Python")
    print("="*55)
    print("1. Cifrar / Descifrar mensaje con RSA")
    print("2. Generar hash (MD5 o SHA256) de un mensaje")
    print("3. Generar certificado digital autofirmado")
    print("4. Firmar digitalmente un documento")
    print("5. Verificar firma digital")
    print("6. Verificar la integridad de un mensaje alterado")
    print("7. Salir")
    print("="*55)

def iniciar_aplicacion():
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-7): ")
        
        if opcion == '1':
            #se llama a la función para cifrar o descifrar un mensaje con RSA
            print("1. Cifrar")
            print("2. Descifrar")
            sub_opcion = input("Seleccione una opción (1-2): ")
            if sub_opcion == '1':
                input_mensaje = input("Ingrese el mensaje a cifrar o la ruta del archivo: ")
                clave_publica = input("Ingrese la ruta de la clave pública (PEM): ")
                openssl_wrapper.cifrar_mensaje_rsa(input_mensaje, clave_publica)
            elif sub_opcion == '2':
                input_mensaje_cifrado = input("Ingrese la ruta del mensaje cifrado: ")
                clave_privada = input("Ingrese la ruta de la clave privada (PEM): ")
                contraseña = getpass.getpass("Ingrese la contraseña para la clave privada: ")
                confirmar_contraseña = getpass.getpass("Confirme la contraseña: ")
                #Verifico que las contraseñas coincidan antes de continuar con el proceso de descifrado
                if contraseña != confirmar_contraseña:
                    print("Las contraseñas no coinciden. Por favor, intente nuevamente.")
                    continue
                openssl_wrapper.descifrar_mensaje_rsa(input_mensaje_cifrado, clave_privada, contraseña)
            else:
                print("Opción no válida. Por favor, seleccione 1 para cifrar o 2 para descifrar.")
            
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de cada operación de cifrado o descifrado

        elif opcion == '2':
            #se llama a la función para generar un hash (MD5 o SHA256) de un mensaje
            print("1. SHA256")
            print("2. MD5")
            sub_opcion = input("Seleccione una opción (1-2): ")
            if sub_opcion == '1':
                input_mensaje = input("Ingrese el mensaje para generar el hash SHA256 o la ruta del archivo: ")
                openssl_wrapper.generar_hash(input_mensaje, "sha256")
            elif sub_opcion == '2':
                input_mensaje = input("Ingrese el mensaje para generar el hash MD5 o la ruta del archivo: ")
                openssl_wrapper.generar_hash(input_mensaje, "md5")
            else:
                print("Opción no válida. Por favor, seleccione 1 para SHA256 o 2 para MD5.")
            
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de cada operación de generación de hash

        elif opcion == '3':
            #se llama a la función para generar un certificado digital autofirmado
            print("Ingrese los siguientes datos para generar el certificado digital autofirmado: ")
            nombre_archivo_CP = input("Nombre del archivo de la clave privada (PEM): ")
            contraseña = getpass.getpass("Ingrese la contraseña para la clave privada: ")
            confirmar_contraseña = getpass.getpass("Confirme la contraseña: ")
            #Verifico que las contraseñas coincidan antes de generar la clave privada
            if contraseña != confirmar_contraseña:
                print("Las contraseñas no coinciden. Por favor, intente nuevamente.")
                continue
            clave_privada = openssl_wrapper.generar_clave_privada_rsa(nombre_archivo_CP, contraseña)
            if clave_privada is None:
                continue  #Si hubo un error al generar la clave privada, se vuelve al menú principal sin continuar con el proceso de generación del certificado
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de generar la clave privada
            
            print("\nAhora ingrese los datos para el certificado digital: ")
            pais = input("Pais (solo 2 caracteres): ").upper()

            if len(pais) != 2:
                print("El código de país debe tener exactamente 2 caracteres. Por favor, intente nuevamente.")
                if os.path.exists(clave_privada) and os.path.isfile(clave_privada):
                    os.remove(clave_privada)  #Elimino la clave privada generada si hubo un error al generar la solicitud de certificado para evitar dejar archivos innecesarios
                continue

            estado_provincia = input("Estado/Provincia: ").upper()
            localidad = input("Localidad: ").upper()
            organizacion = input("Organización: ").upper()
            nombre_comun = input("Nombre común (CN): ").upper()

            solicitud_certificado = openssl_wrapper.generar_CSR(pais, estado_provincia, localidad, organizacion, nombre_comun, clave_privada, contraseña)
            if solicitud_certificado is None:
                if os.path.exists(clave_privada) and os.path.isfile(clave_privada):
                    os.remove(clave_privada)  #Elimino la clave privada generada si hubo un error al generar la solicitud de certificado para evitar dejar archivos innecesarios
                continue  #Si hubo un error al generar la solicitud de certificado, se vuelve al menú principal sin continuar con el proceso de generación del certificado

            nombre_archivo_certificado = input("\nIngrese nombre del archivo para guardar el certificado autofirmado (PEM): ")
            openssl_wrapper.generar_certificado_autofirmado(solicitud_certificado, clave_privada, contraseña, nombre_archivo_certificado)
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de generar el certificado autofirmado

        elif opcion == '4':
            #se llama a la función para firmar digitalmente un documento
            print("Ingrese los siguientes datos para firmar digitalmente un documento: ")
            clave_privada = input("Ingrese la ruta de la clave privada (PEM): ")
            contraseña = getpass.getpass("Ingrese la contraseña para la clave privada: ")
            confirmar_contraseña = getpass.getpass("Confirme la contraseña: ")
            #Verifico que las contraseñas coincidan antes de continuar con el proceso de firma digital
            if contraseña != confirmar_contraseña:
                print("Las contraseñas no coinciden. Por favor, intente nuevamente.")
                continue
            ruta_archivo = input("Ingrese la ruta del archivo a firmar: ")

            hash_binario = openssl_wrapper.calcular_hash_binario(ruta_archivo)
            if hash_binario is None:
                continue  #Si hubo un error al calcular el hash del archivo, se vuelve al menú principal sin continuar con el proceso de firma digital  
            
            openssl_wrapper.firmar_hash(clave_privada, hash_binario, contraseña)
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de firmar digitalmente un documento
        
        elif opcion == '5':
            #se llama a la función para verificar una firma digital
            print("Ingrese los siguientes datos para verificar una firma digital: ")
            
            ruta_certificado = input("Ingrese la ruta del certificado digital (PEM): ")
            clave_publica = openssl_wrapper.extraer_clave_publica_certificado(ruta_certificado)
            if clave_publica is None:
                continue  #Si hubo un error al extraer la clave pública del certificado, se vuelve al menú principal sin continuar con el proceso de verificación de la firma digital
            
            documento_original = input("Ingrese la ruta del documento original: ")
            ruta_hash_binario = openssl_wrapper.calcular_hash_binario(documento_original)
            if ruta_hash_binario is None:
                continue  #Si hubo un error al calcular el hash del documento original, se vuelve al menú principal sin continuar con el proceso de verificación de la firma digital
            
            ruta_firma = input("Ingrese la ruta de la firma digital: ")
            openssl_wrapper.verificar_firma(clave_publica, ruta_hash_binario, ruta_firma)
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de verificar una firma digital
            
        elif opcion == '6':
            #se llama a la función para alterar un mensaje
            print("Ingrese los siguientes datos para verificar una firma digital (Version Alterada): ")
            ruta_certificado = input("Ingrese la ruta del certificado digital (PEM): ")
            clave_publica = openssl_wrapper.extraer_clave_publica_certificado(ruta_certificado)
            if clave_publica is None:
                continue  #Si hubo un error al extraer la clave pública del certificado, se vuelve al menú principal sin continuar con el proceso de verificación de la firma digital
            
            ruta_firma = input("Ingrese la ruta de la firma digital: ")

            documento_original = input("Ingrese la ruta del documento original: ")
            openssl_wrapper.alterar_mensaje(documento_original)  #Esta función altera el mensaje original para demostrar que la verificación de la firma digital detectará la alteración
            ruta_hash_binario = openssl_wrapper.calcular_hash_binario(documento_original)
            if ruta_hash_binario is None:
                continue  #Si hubo un error al calcular el hash del documento original, se vuelve al menú principal sin continuar con el proceso de verificación de la firma digital
            
            openssl_wrapper.verificar_firma(clave_publica, ruta_hash_binario, ruta_firma)
            openssl_wrapper.borrar_archivo_temporal()  #Limpio los archivos temporales después de verificar una firma digital con el mensaje alterado

        elif opcion == '7':
            print("Saliendo de la aplicación.")
            sys.exit(0)
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 7.")


if __name__ == "__main__":    iniciar_aplicacion()