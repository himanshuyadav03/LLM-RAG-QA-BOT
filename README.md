# LLM RAG QA Bot — LangChain, FastEmbed and Groq

A command-line document question-answering prototype that retrieves relevant text from a collection of documents and generates context-based answers using a Groq-hosted language model.

## Architecture

```mermaid
flowchart TD
    D[PDF / DOCX / text files] --> L[Document loaders]
    L --> C[Recursive character splitter]
    C --> E[FastEmbed BGE embeddings]
    E --> F[(FAISS)]
    Q[CLI question] --> R[Similarity retrieval]
    F --> R
    R --> P[Context and question prompt]
    P --> G[Groq LLM]
    G --> A[CLI answer]
```

## Implementation

| Component | Technology |
| --- | --- |
| Document loading | PyPDFLoader, Docx2txtLoader, plain text |
| Chunking | RecursiveCharacterTextSplitter |
| Chunk size / overlap | 500 / 50 characters |
| Embeddings | FastEmbed, BAAI/bge-base-en |
| Vector store | LangChain FAISS |
| Retrieval | Similarity search; configured k=3 (verify against installed LangChain version) |
| Generation | ChatGroq; configured model llama3-70b-8192 |
| Interface | Interactive Python CLI |

The application builds an in-memory index from the configured document paths at startup. The retrieved document text is combined with the question in a custom prompt and sent to the LLM.

## Source structure

| File | Responsibility |
| --- | --- |
| app.py | Application entry point and interactive loop |
| loaders/data_loader.py | Document loading and chunking |
| vectorstore/vectorizer.py | FastEmbed adapter and FAISS indexing |
| rag/rag_pipeline.py | Retrieval and generation |
| prompts/prompt_templates.py | Context-based prompt |
| llms/groq_llm.py | Groq model configuration |

## Local setup

```bash
git clone https://github.com/himanshuyadav03/LLM-RAG-QA-BOT.git
cd LLM-RAG-QA-BOT
python -m venv .venv
```

Activate the environment. The existing requirements file includes many unrelated and Windows-specific packages. A suggested focused dependency set for the inspected source is:

```bash
pip install langchain==0.3.26 langchain-community==0.3.27 langchain-groq==0.3.6 fastembed==0.7.1 faiss-cpu==1.10.0 pypdf docx2txt python-dotenv
```

This dependency set has not been installation-tested.

Create a local .env file with GROQ_API_KEY set to your own key. Do not commit credentials. Check that the configured model in llms/groq_llm.py is available to your Groq account; the original model identifier may require replacement.

The default input paths in app.py are data/DL.docx and data/ML.docx. Supply your own documents at those paths or edit the file list.

```bash
python app.py
```

Enter a question related to the indexed documents, or type exit to quit.

## Example questions

For machine learning and deep learning notes:

- What is the difference between supervised and unsupervised learning?
- Explain overfitting and regularization.
- How does backpropagation work?

These are illustrative queries, not recorded evaluation results.

## Comparison with Study Buddy

This project demonstrates a modular LangChain pipeline, recursive chunking with overlap, FastEmbed and hosted Groq inference. Study Buddy instead uses a FastAPI web interface, fixed character chunks, MiniLM embeddings and local Ollama inference.

## Limitations and future improvements

- Verify the configured Groq model is still supported.
- Pass retrieval count through search_kwargs and test retrieval behavior.
- Handle empty document collections and failed document loading.
- Add persistent indexes, source citations and retrieval evaluation.
- Reduce and validate dependencies in a clean environment.
- Add automated tests and optional API or web interface.

No benchmark results or production deployment are claimed.

## Author

Himanshu Yadav
