import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"


st.title(
    "📄 Document Intelligence System"
)

uploaded_file = st.file_uploader(
    "Upload Document",
    type=[
        "pdf",
        "txt",
        "docx"
    ]
)


if uploaded_file:

    if st.button(
        "Process Document"
    ):

        files = {
            "file":
            uploaded_file
        }

        try:

            response = requests.post(
                f"{API_URL}/upload",
                files=files
            )

            if response.status_code == 200:

                st.success(
                    "Document Uploaded!"
                )

                st.json(
                    response.json()
                )

            else:

                st.error(
                    f"Backend Error: {response.status_code}"
                )

                st.text(
                    response.text
                )

        except Exception as e:
            st.error(str(e))


question = st.text_input(
    "Ask a Question"
)


if st.button(
    "Get Answer"
):

    try:

        response = requests.post(
            f"{API_URL}/ask",
            data={
                "query":
                question
            }
        )

        if response.status_code == 200:

            result = response.json()

            st.subheader(
                "Answer"
            )

            st.write(
                result.get(
                    "answer",
                    "No answer found."
                )
            )

            # Only show context if sources exist
            if "sources" in result:

                st.subheader(
                    "Retrieved Context"
                )

                for src in result[
                    "sources"
                ]:
                    st.info(src)

        else:

            st.error(
                f"Backend Error: {response.status_code}"
            )

            st.text(
                response.text
            )

    except Exception as e:
        st.error(str(e))