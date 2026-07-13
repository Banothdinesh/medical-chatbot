import streamlit as st

from llm import retrieve, build_context, ask_llm

st.set_page_config(
    page_title="Medical RAG Assistant",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Medical RAG Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input(
    "Ask a medical question..."
)

if question:

    # User message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Searching knowledge base..."):

        results = retrieve(question)

        context = build_context(results)

        try:
            answer = ask_llm(
                question,
                context
            )
        except Exception as exc:
            st.error(
                "LLM call failed. Please make sure your local model server is running "
                "or set OPENAI_API_KEY in .env."
            )
            answer = (
                "I cannot answer because the LLM call failed. "
                f"Error: {exc}"
            )

    # Assistant message
    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Debug section
    with st.expander(
        "Retrieved Context"
    ):
        st.text(context[:10000])

    with st.expander(
        "Retrieved Chunks"
    ):
        st.dataframe(results)