from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

def load_documents(paths: list[str]) -> list[Document]:
    print("Chunking documents...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    all_chunks = []

    for path in paths:
        try:
            if path.lower().endswith(".pdf"):
                loader = PyPDFLoader(path)
            elif path.lower().endswith(".docx"):
                loader = Docx2txtLoader(path)
            else:
                with open(path, "r", encoding="utf-8") as file:
                    text = file.read()
                loader = None
                docs = [Document(page_content=text, metadata={"source": path})]

            if loader:
                docs = loader.load()

            chunks = text_splitter.split_documents(docs)
            all_chunks.extend(chunks)

        except Exception as e:
            print(f"Failed to load {path}: {e}")

    return all_chunks
