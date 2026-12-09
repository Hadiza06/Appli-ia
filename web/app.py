import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "Tu réponds en français, de façon concise.")

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    with st.spinner("Réflexion..."):
        try:
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={
                    "model": MODEL,
                    "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.msgs,
                    "stream": False,
                },
                timeout=300,
            )
            data = r.json()
            if "error" in data:
                answer = None
                st.error(
                    f"Erreur d'Ollama : {data['error']}\n\n"
                    f"Action : téléchargez le modèle avec "
                    f"`docker compose exec ollama ollama pull {MODEL}`"
                )
            else:
                answer = data["message"]["content"]
        except requests.exceptions.ConnectionError:
            answer = None
            st.error(
                "Impossible de joindre le serveur Ollama.\n\n"
                "Action : démarrez-le avec `docker compose start ollama`"
            )
        except requests.exceptions.Timeout:
            answer = None
            st.error("Ollama met trop de temps à répondre. Réessayez dans un instant.")

    if answer:
        st.session_state.msgs.append({"role": "assistant", "content": answer})
        st.chat_message("assistant").write(answer)
    else:
        st.session_state.msgs.pop()