import streamlit as st
import requests

st.set_page_config(
    page_title="MINDX IA",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080D1A, #111B35);
    color: white;
}
section[data-testid="stSidebar"] {
    background: #0B1224;
    border-right: 1px solid #26365D;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stChatMessage {
    background: #17233D;
    border: 1px solid #293B65;
    border-radius: 16px;
    padding: 12px;
}
.stChatInput textarea {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🧠 MINDX IA")
    st.caption("YOUR PERSONAL AI")
    st.divider()
    st.write("💬 Assistant")
    st.write("⚙️ Modèle : gemma4:e2b")
    st.divider()
    if st.button("🗑️ Nouvelle conversation"):
        st.session_state.messages = []
        st.rerun()

st.title("✨ MINDX IA")
st.caption("Votre assistant intelligent, disponible à tout moment.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Posez votre question à MINDX IA...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("MINDX réfléchit..."):
            try:
                response = requests.post(
                    "http://localhost:11434/api/chat",
                    json={
                        "model": "gemma4:e2b",
                        "messages": st.session_state.messages,
                        "stream": False
                    },
                    timeout=180
                )
                response.raise_for_status()
                answer = response.json()["message"]["content"]
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Erreur de connexion : {e}")
