# Knowledge-base Search Engine

This repository provides a working **Knowledge-base Search Engine** using:
- **FastAPI** backend (ingest documents, query)
- **LangChain** for RAG (text splitting, embeddings, retrieval)
- **Chroma** local vector store
- **OpenAI** LLM & embeddings (requires `OPENAI_API_KEY`)
- **Streamlit** frontend (simple UI to upload documents & query)

## File tree

kb-search/
├── app/
│   ├── main.py
│   ├── ingest.py
│   ├── retrieval.py
│   └── utils.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .env.example

## Quick start
1. Create a virtual environment and activate it.
2. Install dependencies: `pip install -r requirements.txt`
3. Set `OPENAI_API_KEY` in your environment or in a .env file.
4. Start the FastAPI server: `uvicorn app.main:app --reload --port 8000`
5. (Optional) Run the Streamlit UI: `streamlit run streamlit_app.py`

## Notes
- This is a minimal example intended for learning and prototyping. For production, add authentication, better error handling, and secured API keys.
