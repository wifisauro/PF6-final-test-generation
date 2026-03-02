import requests
import json

def dish_fetch(eleccion):
    url = "https://api-colombia.com/api/v1/TypicalDish"
    response = requests.get(url)

    if response.status_code != 200:
        return {"error": "No se pudo conectar a la API"}

    platos = response.json()

    indice = eleccion - 1

    if indice < 0 or indice >= len(platos):
        return {"error": "Número inválido"}

    return platos[indice]  # Devuelve todo el diccionario original


def mostrar_plato(plato):
    if "error" in plato:
        print("\n❌", plato["error"])
        return

    print("\n" + "=" * 50)
    print(f"🍽️  {plato.get('name', 'Nombre no disponible').upper()}")
    print("=" * 50)
    # Mostramos todo el JSON formateado
    print(json.dumps(plato, indent=4, ensure_ascii=False))
    print("=" * 50 + "\n")


def main():
    print("🇨🇴 Bienvenido a nuestro menú de gastronomía típica 🇨🇴")
    print("Ingresa un número para saber más de nuestra increíble gastronomía")
    eleccion = int(input("👉 Número del plato: "))

    plato = dish_fetch(eleccion)
    mostrar_plato(plato)


if __name__ == "__main__":
    main()