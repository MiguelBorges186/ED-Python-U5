import hashlib
import os

def calcular_hash_archivo(ruta_archivo):
    sha256_hash = hashlib.sha256()
    
    try:
        with open(ruta_archivo, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except PermissionError:
        return "Error: Permiso denegado"
    except Exception as e:
        return f"Error: {e}"

def hashear_carpeta(ruta_carpeta):
    if not os.path.exists(ruta_carpeta):
        print(f"Error: La carpeta '{ruta_carpeta}' no existe.")
        return

    print(f"\nProcesando archivos en: {ruta_carpeta}")
    print("-" * 80)
    print(f"{'ARCHIVO':<40} | {'HASH (SHA-256)'}")
    print("-" * 80)

    for carpeta_raiz, carpetas, archivos in os.walk(ruta_carpeta):
        for archivo in archivos:
            ruta_completa = os.path.join(carpeta_raiz, archivo)
            hash_resultado = calcular_hash_archivo(ruta_completa)
            
            print(f"{archivo:<40} | {hash_resultado}")

if __name__ == "__main__":
    carpeta_a_analizar = input("Ingresa la ruta de la carpeta (o presiona Enter para usar la actual): ")
    
    if carpeta_a_analizar.strip() == "":
        carpeta_a_analizar = "."
        
    hashear_carpeta(carpeta_a_analizar)