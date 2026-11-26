import streamlit as st
import requests


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Agentic AI",
    page_icon="🤖"
)

st.title("🤖 Agentic AI")
st.caption("Ask questions, solve problems, analyze documents, and have a conversation.")


# --------------------------------------------------
# Session state
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# Document input
# --------------------------------------------------

document = st.text_area(
    "Paste document (optional)",
    placeholder="Paste a document here if you want me to summarize or analyze it..."
)


# --------------------------------------------------
# Display previous messages
# --------------------------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# --------------------------------------------------
# User input
# --------------------------------------------------

user_input = st.chat_input("Ask anything...")


if user_input:

    # ----------------------------------------------
    # Show user message
    # ----------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)


    # ----------------------------------------------
    # Send conversation to backend
    # ----------------------------------------------

    try:

        response = requests.post(
    "http://127.0.0.1:8000/agent",

            json={
                "question": user_input,
                "document": document if document.strip() else None,
                "history": st.session_state.messages[:-1]
            },

            timeout=120
        )


        # ------------------------------------------
        # Process backend response
        # ------------------------------------------

        if response.status_code == 200:

            result = response.json().get("result", {})

            if isinstance(result, dict):

                if "answer" in result:

                    answer = result["answer"]

                elif "document" in result:

                    answer = (
                        f"### Summary\n\n"
                        f"{result['document']}\n\n"
                        f"### Keywords\n\n"
                        f"{', '.join(result.get('keywords', []))}"
                    )

                elif "summary" in result:

                    answer = (
                        f"### Summary\n\n"
                        f"{result['summary']}\n\n"
                        f"### Keywords\n\n"
                        f"{', '.join(result.get('keywords', []))}"
                    )

                else:

                    answer = str(result)

            else:

                answer = str(result)


            # --------------------------------------
            # Save assistant response
            # --------------------------------------

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )


            # --------------------------------------
            # Display assistant response
            # --------------------------------------

            with st.chat_message("assistant"):
                st.markdown(answer)


        else:

            st.error(
                f"Server Error: {response.status_code}\n\n"
                f"{response.text}"
            )


    except requests.exceptions.Timeout:

        st.error(
            "The backend took too long to respond. "
            "Please try again."
        )


    except requests.exceptions.RequestException as e:

        st.error(
            f"Could not connect to the backend: {str(e)}"
        )