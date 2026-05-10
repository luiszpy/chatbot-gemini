import streamlit as st
import google.generativeai as genai

genai.configure(api_key="API_HERE")
model = genai.GenerativeModel("gemini-2.5-flash-lite")

st.title("#ChatBot")

if "msg_list" not in st.session_state:
    st.session_state["msg_list"] = []

for msg in st.session_state["msg_list"]:
    role = "assistant" if msg["role"] == "model" else "user"
    st.chat_message("role").write(msg["parts"])

umsg = st.chat_input("Type your mensage")

if umsg:
     st.session_state["msg_list"].append({"role": "user", "parts": umsg})
     st.chat_message("user").write(umsg)

     chatbot = model.start_chat(history=st.session_state["msg_list"][:-1])
     airesponse = chatbot.send_message(umsg).text
     st.session_state["msg_list"].append({"role": "model", "parts": airesponse})
     st.chat_message("assistant").write(airesponse)