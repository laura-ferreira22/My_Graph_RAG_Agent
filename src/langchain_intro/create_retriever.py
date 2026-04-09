from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

REVIEWS_CHROMA_PATH = "chroma_data"


def get_retriever():
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        persist_directory=REVIEWS_CHROMA_PATH,
        embedding_function=embeddings
    )

    return vectorstore.as_retriever(search_kwargs={"k": 10})