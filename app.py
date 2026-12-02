import streamlit as st
from sentence_transformers import SentenceTransformer
from vector_db import VectorDB
from utilits import generate_id , generate_payload
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')
     
def __main__():
    st.title("Vector Database Search App")
    vector_db = VectorDB()
    model = load_model()
    tab1 , tab2 = st.tabs(["Insert Data" , "Similarity Search"])
    with tab1 :
        st.subheader("Insert Data into Vector Database")
        text = st.text_input("Enter a word or sentence to insert into the database:")
        if st.button("Insert"):
            if text :
                embedded_text = model.encode(text).tolist()
                id =  generate_id(text)
                payload =generate_payload(text)
                vector_db.insert_data([embedded_text],[payload],[id])
                st.success("Data inserted successfully!")
            else :
                st.warning("Insert a word or sentence before clicking the Insert button.")
    with tab2 :
        st.subheader("Search for similar words or sentences in the Vector Database")
        search_query = st.text_input("Enter a word or sentence to search for similar entries:")
        if st.button("Search"):
            if search_query :
                embedding_query = model.encode(search_query).tolist()
                searchresults = vector_db.search(embedding_query)
                if searchresults:
                    st.subheader("Search Results:")
                    for i , result in enumerate(searchresults,1):
                        st.write(f"i : {i}~~ Similarity Score: {result.score}~~payload: {result.payload['text']}")
                else:
                    st.info("No Result")            
    

if __name__ == "__main__":
    __main__()