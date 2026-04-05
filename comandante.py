from multiprocessing.connection import Listener
import time

ADDRESS = ('localhost', 6000)
AUTHKEY = b'secreto'

# Lista de misiones
misiones = [
    {"id": 1, "mensaje": "suma_digitos", "data": 274961},
    {"id": 2, "mensaje": "anagrama", "data": "otnerc"},
    {"id": 3, "mensaje": "frecuencia", "data": "infiltracion"},
    {"id": 4, "mensaje": "binario", "data": 1337},
]

def validar_respuesta(mision, respuesta):
    if mision["mensaje"] == "suma_digitos":
        return respuesta == sum(map(int, str(mision["data"])))

    elif mision["mensaje"] == "anagrama":
        return respuesta == "centro"

    elif mision["mensaje"] == "frecuencia":
        from collections import Counter
        return respuesta == Counter(mision["data"]).most_common(1)[0][0]

    elif mision["mensaje"] == "binario":
        return respuesta == bin(mision["data"])[2:]

    return False


def main():
    listener = Listener(ADDRESS, authkey=AUTHKEY)
    print("🕵️ Comandante escuchando...")

    agentes = []

    # Esperar 2 agentes
    for i in range(2):
        conn = listener.accept()
        print(f"Agente conectado: {listener.last_accepted}")
        agentes.append(conn)

    resultados = {}

    for mision in misiones:
        print(f"\n📡 Enviando misión {mision['id']}")

        for conn in agentes:
            conn.send(mision)

        for conn in agentes:
            inicio = time.time()
            respuesta = conn.recv()
            fin = time.time()

            correcto = validar_respuesta(mision, respuesta["respuesta"])

            agente_id = respuesta["agente"]
            tiempo = fin - inicio

            print(f"Agente {agente_id} respondió: {respuesta['respuesta']} "
                  f"{'✅' if correcto else '❌'} en {tiempo:.4f}s")

            if agente_id not in resultados:
                resultados[agente_id] = {"aciertos": 0, "tiempo": 0}

            if correcto:
                resultados[agente_id]["aciertos"] += 1
                resultados[agente_id]["tiempo"] += tiempo

    print("\n🏆 RESULTADOS FINALES")
    for agente, data in resultados.items():
        print(f"Agente {agente}: {data}")

    listener.close()


if __name__ == "__main__":
    main()