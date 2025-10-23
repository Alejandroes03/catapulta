import turtle
import time
from palitos_de_madera import PalitosDeMadera
from gomas import Gomas
from pegamento_instantaneo import PegamentoInstantaneo
from pinzas import Pinzas
from proyectil import Proyectil

def elegir_preset():
    presets = {
        "1": {"nombre": "Entrenamiento", "velocidad": 90,  "angulo": 35},
        "2": {"nombre": "Batalla",       "velocidad": 130, "angulo": 45},
        "3": {"nombre": "Larga distancia","velocidad": 150, "angulo": 50},
        "4": {"nombre": "Personalizado"}
    }
    print("\nPresets:")
    for k, v in presets.items():
        if "velocidad" in v:
            print(f"{k}. {v['nombre']} (v={v['velocidad']}, a={v['angulo']})")
        else:
            print(f"{k}. {v['nombre']}")
    elec = input("Elige preset (1-4): ").strip() or "1"
    if elec not in presets:
        elec = "1"
    if elec != "4":
        p = presets[elec]
        return p["velocidad"], p["angulo"]
    try:
        vel = float(input("Velocidad [110]: ").strip() or "110")
        ang = float(input("Angulo [40]: ").strip() or "40")
    except ValueError:
        vel, ang = 110, 40
    return vel, ang

def main():
    pantalla = turtle.Screen()
    pantalla.bgcolor("lightblue")
    pantalla.title("Catapulta - Demo")

    estructura = PalitosDeMadera()
    gomas = Gomas()
    pegamento = PegamentoInstantaneo()
    pinzas = Pinzas()

    estructura.construir()
    gomas.colocar()
    pegamento.unir(estructura, gomas)
    pinzas.colocar()

    velocidad, angulo = elegir_preset()
    p = Proyectil(color="gray", size=1.0)
    input("Presiona Enter para lanzar...")
    pinzas.soltar()
    time.sleep(0.2)
    p.lanzar(velocidad=velocidad, angulo=angulo)
    print("Fin demo. Cierra la ventana.")
    try:
        turtle.done()
    except turtle.Terminator:
        pass

if __name__ == "__main__":
    main()