# -----------------------------------
# CREATE RETRIEVER
# -----------------------------------

def create_retriever(vectorstore):

    retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 1
        }
    )

    return retriever