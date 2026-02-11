import streamlit as st
from graph import app



st.title("Agentic Rag")
query=st.text_input("Enter the query :")
if st.button("Submit"):
    if query:
        output=app.invoke({"query":query})
        st.write(output['final'])
    else:
        st.write("Please enter a query")

