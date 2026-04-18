import time
import sys

# Colores
ROJO = '\033[91m'
AZUL = '\033[94m'
CIAN = '\033[96m'
BLANCO = '\033[97m'
RESET = '\033[0m'

def efecto_escaneo():
    lineas = [
        "Analizando patrones biométricos...",
        "Buscando rastro de ADN arácnido...",
        "Verificando credenciales de Avenger...",
        "ACCESO AUTORIZADO."
    ]
    for linea in lineas:
        sys.stdout.write(f"\r{CIAN}[SISTEMA]: {linea}{RESET}")
        sys.stdout.flush()
        time.sleep(1.5)
    print("\n")

def mostrar_spiderman():
    # Arte ASCII de la máscara de Spider-Man
    mascara = f"""
{ROJO}           ██████████████
        ████████████████████
      ████████████████████████
     ██████████████████████████
    ████████████████████████████
    ████████{BLANCO}██████████{ROJO}████████
    ██████{BLANCO}██████████████{ROJO}██████
    ████{BLANCO}██████████████████{ROJO}████
    ████{BLANCO}██████████████████{ROJO}████
     ████{BLANCO}████████████████{ROJO}████
      ██████{BLANCO}████████████{ROJO}████
        ████████{BLANCO}██████{ROJO}██████
          ██████████████████
            ██████████████{RESET}
    """
    print(mascara)

def programa_principal():
    print(f"{AZUL}=================================================={RESET}")
    print(f"{ROJO}       PROTOCOLO 'SENSE-SPIDEY' ACTIVADO          {RESET}")
    print(f"{AZUL}=================================================={RESET}")
    
    nombre = input("\nIdentifícate para continuar: ")
    
    if "roomer" in nombre.lower():
        efecto_escaneo()
        mostrar_spiderman()
        
        print(f"{BLANCO}¡Hola, {ROJO}Peter Parker{BLANCO}! Tu Spider-Sense debería decirte que{RESET}")
        print(f"{BLANCO}hay una sorpresa esperándote hoy.{RESET}\n")
        
        time.sleep(1)
        print(f"{CIAN}--- OBJETIVOS DE LA MISIÓN ---{RESET}")
        print(f"{VERDE}✔{RESET} Abrir la caja temática personalizada.")
        print(f"{VERDE}✔{RESET} Ganar todas las partidas de videojuegos.")
        print(f"{VERDE}✔{RESET} Disfrutar de tu cena favorita.")
        
        print(f"\n{AZUL}__________________________________________________{RESET}")
        print(f"Firmado: {ROJO}Tu MJ e Ingeniera favorita.{RESET}")
        input("\n[Presiona ENTER para cerrar el sistema]")
    else:
        print(f"\n{ROJO}ERROR: Usuario no reconocido. Alerta a S.H.I.E.L.D.{RESET}")

# Para que el color VERDE funcione arriba
VERDE = '\033[92m'

if __name__ == "__main__":
    programa_principal()
