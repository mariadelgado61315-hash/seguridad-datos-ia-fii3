# Mecanismo de Anonimización Previa para el Intercambio Seguro de Información con IA

Prototipo de filtrado y sanitización local de consultas (*prompts*) desarrollado para el curso **Fundamentos de Investigación para la Innovación III** (Tecnología en Sistemas Informáticos - Universidad de Caldas).

## Autores
* **Pablo Emilio Villegas** — `pablo.villegas48208@ucaldas.edu.co`
* **María Alejandra Delgado** — `maria.delgado61315@ucaldas.edu.co`

## Descripción del Artefacto
El sistema actúa como una capa intermedia local que intercepta texto antes de ser enviado a modelos de lenguaje externos (LLMs), detectando y enmascarando datos personales y credenciales técnicas en cumplimiento de la **Ley Estatutaria 1581 de 2012** (Colombia). Una vez recibida la respuesta de la IA, el sistema restituye los valores originales localmente mediante una tabla volátil en memoria RAM.

## Estructura del Repositorio
* `sanitizador.py`: Implementación del motor de detección, enmascaramiento y restitución local.
* `evaluacion.py`: Script experimental para medir precisión, *recall* y latencia ($\Delta t$) sobre el conjunto de pruebas.
* `datos_prueba.json`: Conjunto de consultas sintéticas (sin datos reales de terceros) para reproducir los resultados reportados en el *short paper*.
* `requirements.txt`: Dependencias del entorno (utiliza únicamente librerías estándar de Python 3.9+).

## Ejecución Rápida
1. Clonar el repositorio:
   ```bash
   git clone [https://github.com/mariadelgado61315-hash/seguridad-datos-ia-fii3.git](https://github.com/mariadelgado61315-hash/seguridad-datos-ia-fii3.git)
   cd seguridad-datos-ia-fii3# seguridad-datos-ia-fii3
