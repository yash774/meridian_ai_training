import os
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

DATA_PATH = "data"
VECTOR_DB_PATH = "vector_db"


class RAGPipeline:

    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = self.build_vector_db()

    # 🔥 LOAD PDF FILES
    def load_documents(self):

        documents = []

        files = os.listdir(DATA_PATH)
        print("FILES FOUND:", files)

        for file in files:

            file_path = os.path.join(DATA_PATH, file)

            # ✅ ONLY PDF FILES
            if file.endswith(".pdf"):

                loader = PyPDFLoader(file_path)
                docs = loader.load()

                documents.extend(docs)

        return documents

    # 🔥 BUILD VECTOR DB
    def build_vector_db(self):

        docs = self.load_documents()

        if not docs:
            raise Exception("No PDF documents found in /data folder")

        splitter = CharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = splitter.split_documents(docs)

        vector_store = FAISS.from_documents(
            chunks,
            self.embeddings
        )

        vector_store.save_local(VECTOR_DB_PATH)

        return vector_store

    def retrieve(self, query: str, k=5):

        docs = self.vector_store.similarity_search(query, k=k)

        return "\n\n".join([d.page_content for d in docs])