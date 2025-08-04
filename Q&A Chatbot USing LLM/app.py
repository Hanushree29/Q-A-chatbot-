import streamlit as st
import cohere

# Load Cohere API key
COHERE_API_KEY = "nr9PtB5O77aUh56NUpSECVUlMZddXiujWBZ6mSt9"  # Replace with your actual API key

# Initialize Cohere client
co = cohere.Client(COHERE_API_KEY)

# Function to get response from Cohere
def get_cohere_response(question):
    response = co.generate(
        model="command",  # Use "command-light" for a lighter version
        prompt=question,
        max_tokens=100,  # Limit response length
        temperature=0.5  # Adjust creativity
    )
    return response.generations[0].text.strip()  # Get the first response and remove extra spaces

# Streamlit app configuration
st.set_page_config(page_title="Q&A Chatbot ")
st.header("Q&A Chatbot")

# Input field
question = st.text_input("Ask a question:", key="input")

# Submit button
if st.button("Get Answer"):
    if question.strip():  # Check if input is not empty
        response = get_cohere_response(question)
        st.subheader("Response:")
        st.write(response)
    else:
        st.warning("Please enter a question before submitting.")
