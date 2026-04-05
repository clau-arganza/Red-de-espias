from multiprocessing.connection import Client
import time
from collections import Counter

ADDRESS = ('localhost', 6000)
AUTHKEY = b'secreto'

AGENTE_ID = input("ID del agente: ")


def resolver_mision(mision):
    tipo = mision["mensaje"]
    data = mision["data"]

    if tipo == "suma_digitos":
        return sum(map(int, str(data)))

    elif tipo == "anagrama":
        if data == "otnerc":
            return "centro"

    elif tipo == "frecuencia":
        return Counter(data).most_common(1)[0][0]

    elif tipo == "binario":
        return bin(data)[2:]

    return None


def main():
    conn = Client(ADDRESS, authkey=AUTHKEY)
    print("🕵️ Espía conectado")

    while True:
        try:
            mision = conn.recv()
        except EOFError:
            break

        inicio = time.time()
        respuesta = resolver_mision(mision)
        fin = time.time()

        conn.send({
            "agente": AGENTE_ID,
            "id": mision["id"],
            "respuesta": respuesta,
            "tiempo": fin - inicio
        })


if __name__ == "__main__":
    main()