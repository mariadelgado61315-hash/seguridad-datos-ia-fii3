import json
from sanitizador import SanitizadorIA

def ejecutar_evaluacion():
    with open("datos_prueba.json", "r", encoding="utf-8") as f:
        casos = json.load(f)

    filtro = SanitizadorIA()
    total_esperados = 0
    total_detectados = 0

    for caso in casos:
        _, mapa, latencia = filtro.sanitizar(caso["prompt"])
        valores_detectados = list(mapa.values())
        aciertos = sum(1 for item in caso["esperado"] if item in valores_detectados)
        
        total_esperados += len(caso["esperado"])
        total_detectados += aciertos
        print(f"Caso {caso['id']} ({caso['categoria']}): {aciertos}/{len(caso['esperado'])} detectados | Latencia: {latencia:.3f} ms")

    recall_global = (total_detectados / total_esperados) * 100
    print(f"\nExhaustividad (Recall) en muestra de validacion: {recall_global:.1f}%")

if __name__ == "__main__":
    ejecutar_evaluacion()
