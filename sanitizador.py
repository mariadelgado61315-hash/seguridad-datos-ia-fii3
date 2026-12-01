### 2. Archivo: `sanitizador.py`
```python
import re
import time
from typing import Tuple, Dict

class SanitizadorIA:
    def __init__(self):
        self.patrones = {
            "EMAIL": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
            "CEDULA": r"\b\d{7,10}\b",
            "TELEFONO": r"\b3\d{9}\b",
            "API_KEY": r"\b(sk-[a-zA-Z0-9_-]{15,}|ghp_[a-zA-Z0-9]{20,})\b",
            "NOMBRE": r"\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?:\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)+\b"
        }

    def sanitizar(self, prompt: str) -> Tuple[str, Dict[str, str], float]:
        inicio = time.perf_counter()
        prompt_seguro = prompt
        mapa_reversion = {}
        contador = 1

        for tipo, regex in self.patrones.items():
            coincidencias = re.findall(regex, prompt_seguro)
            for valor in coincidencias:
                if isinstance(valor, tuple):
                    valor = valor[0]
                etiqueta = f"[{tipo}_{contador}]"
                mapa_reversion[etiqueta] = valor
                prompt_seguro = prompt_seguro.replace(valor, etiqueta, 1)
                contador += 1

        latencia_ms = (time.perf_counter() - inicio) * 1000
        return prompt_seguro, mapa_reversion, latencia_ms

    def restituir(self, respuesta_ia: str, mapa_reversion: Dict[str, str]) -> str:
        respuesta_final = respuesta_ia
        for etiqueta, valor_original in mapa_reversion.items():
            respuesta_final = respuesta_final.replace(etiqueta, valor_original)
        return respuesta_final

if __name__ == "__main__":
    filtro = SanitizadorIA()
    consulta = (
        "Revisa el contrato de Juan Pérez con cédula 1053812345, "
        "teléfono 3104567890 y correo juan.perez@empresa.com. "
        "La clave es sk-proj1234567890abcdefghij."
    )
    
    seguro, llave, dt = filtro.sanitizar(consulta)
    print(f"Prompt enviado a la IA: {seguro}")
    print(f"Llave volátil local: {llave}")
    print(f"Latencia de sanitización: {dt:.2f} ms")
    
    respuesta_simulada = "El contrato asociado a [NOMBRE_5] ([CEDULA_2]) y [EMAIL_1] está aprobado."
    print(f"Respuesta restituida: {filtro.restituir(respuesta_simulada, llave)}")
