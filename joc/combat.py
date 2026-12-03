import random

def atacar(atacant, defensor):
    dany = random.randint(5, 20)
    defensor["vida"] = max(0, defensor["vida"] - dany)
    print(f"{atacant['nom']} ataca a {defensor['nom']} i li treu {dany} de vida!")

if __name__ == "__main__":
    p1 = {"nom": "Guerrer", "vida": 100, "or": 10}
    p2 = {"nom": "Mag", "vida": 100, "or": 10}
    atacar(p1, p2)
    print("Vida restant del Mag:", p2["vida"])
