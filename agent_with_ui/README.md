# Agente Conversacional con Interfaz Web

Este proyecto implementa un agente conversacional inteligente utilizando el modelo **Mistral** de Ollama, con una interfaz web interactiva desarrollada en **Streamlit**. El agente mantiene el historial de la conversación y responde de manera contextual a las preguntas del usuario.

## Características

- Interfaz web sencilla y amigable.
- Memoria de chat: el agente recuerda el historial de la conversación.
- Integración con **Ollama** y el modelo **Mistral**.
- Orquestación de mensajes y prompts con **LangChain**.

## Herramientas utilizadas

- [Ollama](https://ollama.com/) (modelo: Mistral)
- [Streamlit](https://streamlit.io/) (UI web)
- [LangChain](https://python.langchain.com/) (gestión de prompts y memoria)
- Python 3.8+

## Instalación

1. Instala las dependencias:
   ```bash
   pip install -r ../../requirements.txt
   ```

2. Asegúrate de tener **Ollama** instalado y el modelo **Mistral** descargado.

## Ejecución

Desde la carpeta raíz del repositorio, ejecuta:

```bash
streamlit run agent_with_ui/complete_agent.py
```

## Uso

- Escribe tu pregunta en el campo de texto y presiona Enter.
- El agente responderá y mostrará el historial completo de la conversación.

![Demo del agente](test.png)
## Estructura

- `complete_agent.py`: Código principal del agente con interfaz web.

## Licencia

MIT
