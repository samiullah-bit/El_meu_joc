def crear_jugador(nom):
    return {
        "nom": nom,
        "vida": 100,
        "or": 10
    }

if __name__ == "__main__":
    jugador_prova = crear_jugador("Anna")
    print(jugador_prova)
  