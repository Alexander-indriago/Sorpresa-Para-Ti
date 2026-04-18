import time
import sys

# Definimos los colores
VERDE = '\033[92m'
AZUL = '\033[94m'
ROJO = '\033[91m'
CIAN = '\033[96m'
RESET = '\033[0m' # Esto vuelve el texto a la normalidad

def cuenta_regresiva(segundos):
    for i in range(segundos, 0, -1):
        # El texto saldrá en Cian
        sys.stdout.write(f"\r{CIAN}[!] INICIANDO PROTOCOLO EN: {i}... {RESET}")
        sys.stdout.flush()
        time.sleep(1)
    print(f"\n\n{VERDE}--- ACCESO AUTORIZADO ---{RESET}\n")

def programa_regalo():
    print(f"{AZUL}==================================================")
    print("       SISTEMA DE SEGURIDAD 'AMOR-OS' v3.0        ")
    print(f"    PROYECTO DE INGENIERÍA: REGALO ESPECIAL       ")
    print(f"=================================================={RESET}")
    
    usuario = input("\nIdentifíquese, Agente: ")
    
    if "roomer" in usuario.lower():
        print(f"\n{VERDE}Verificando identidad...{RESET}")
        time.sleep(1)
        
        cuenta_regresiva(5)
        
        print(f"¡Hola, mi {AZUL} Peluche {RESET} favorito! ❤️")
        print(f"{CIAN}Has desbloqueado el itinerario secreto de hoy:{RESET}")
        
        operaciones = [
            "1. Desencriptar la caja sorpresa temática.",
            "2. Sesión intensiva de Gaming.",
            "3. Protocolo de alimentación: Cena especial.",
            "4. Maratón de películas en el cuartel general."
        ]
        
        for op in operaciones:
            time.sleep(1.2)
            print(f" {VERDE}[OK]{RESET} {op}")
        
        print(f"\n{AZUL}--------------------------------------------------")
        print("  ESTADO DE LA MISIÓN: ESPERANDO POR TI ")
        print(f"--------------------------------------------------{RESET}")
        input("\nPresiona ENTER para confirmar...")
        print(f"\n{VERDE}¡Nos vemos pronto! Att: Tu Ingeniera favorita. 😍{RESET}")
        
    else:
        print(f"\n{ROJO}[ERROR] Acceso denegado. El sistema se autodestruirá...{RESET}")
        time.sleep(1)
        for i in range(3, 0, -1):
            print(f"{ROJO}{i}...{RESET}")
            time.sleep(1)
        print(f"{CIAN}¡Es broma! Pero busca a María para entrar. 😉{RESET}")

if __name__ == "__main__":
    programa_regalo()
