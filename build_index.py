from source.rag_pipeline import RAGPipeline

if __name__ == "__main__":
    print("Building vector database from /data ...")
    rag = RAGPipeline()
    print("Vector DB created successfully!")