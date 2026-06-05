import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from sentence_transformers import CrossEncoder

# =====================
# LOAD ENV
# =====================
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# =====================
# LOAD DATA
# =====================
loader = PyPDFLoader("sample.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(docs)

# =====================
# EMBEDDINGS + VECTOR DB
# =====================
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = FAISS.from_documents(chunks, embeddings)

# =====================
# LLM (GROQ)
# =====================
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.1-8b-instant",
    temperature=0.3
)

# =====================
# PROMPT
# =====================
prompt = ChatPromptTemplate.from_template("""
You are an AI assistant.

Use ONLY the given context to answer.

Context:
{context}

Question:
{question}

Answer clearly and simply:
""")

parser = StrOutputParser()

# =====================
# CROSS-ENCODER RERANKER
# =====================
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

# =====================
# RETRIEVE TOP K
# =====================
def retrieve(query, k=10):
    return vector_db.similarity_search(query, k=k)

# =====================
# RERANK FUNCTION
# =====================
def rerank(query, docs):
    pairs = [(query, doc.page_content) for doc in docs]
    scores = reranker.predict(pairs)

    scored_docs = list(zip(docs, scores))
    scored_docs.sort(key=lambda x: x[1], reverse=True)

    return [doc for doc, score in scored_docs]

# =====================
# RAG PIPELINE
# =====================
def ask(query, use_rerank=False):

    # Step 1: Retrieve top 10
    docs = retrieve(query, k=10)

    print("\n🔎 Retrieved Top 10 Docs")

    # Step 2: Optional reranking
    if use_rerank:
        docs = rerank(query, docs)
        print("⚡ After Re-ranking applied")

    # Step 3: pick top 3 final chunks
    final_docs = docs[:3]

    context = "\n\n".join([d.page_content for d in final_docs])

    chain = prompt | llm | parser

    answer = chain.invoke({
        "context": context,
        "question": query
    })

    return answer, final_docs

# =====================
# TEST QUERIES
# =====================
questions = [
    "What is AI?",
    "Explain machine learning",
    "What are applications of AI?"
]

# =====================
# EVALUATION
# =====================
for q in questions:

    print("\n" + "="*80)
    print("QUESTION:", q)

    # WITHOUT reranking
    print("\n--- WITHOUT RERANKING ---")
    ans1, docs1 = ask(q, use_rerank=False)
    print("\nANSWER:\n", ans1)
    print("\nTOP CHUNK:\n", docs1[0].page_content[:300])

    # WITH reranking
    print("\n--- WITH RERANKING ---")
    ans2, docs2 = ask(q, use_rerank=True)
    print("\nANSWER:\n", ans2)
    print("\nTOP CHUNK:\n", docs2[0].page_content[:300])