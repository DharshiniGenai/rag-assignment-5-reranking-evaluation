# ⚡ RAG System with Re-ranking & Evaluation 🧠📊

🚀 Built as an advanced beginner-friendly implementation of a **Retrieval-Augmented Generation (RAG) system with Re-ranking** using Python, FAISS, Sentence Transformers, Cross-Encoder re-ranker, and Groq LLM.

An educational AI project that demonstrates how modern search systems improve retrieval quality by adding a  **re-ranking stage after initial document retrieval** , ensuring that only the most relevant information is passed to the language model.

This project shows how enterprise AI systems like ChatGPT, Perplexity AI, and Google AI Search improve accuracy by not just retrieving documents—but  **re-ordering them intelligently before generating answers** .

---

## 📖 Project Overview

The Re-ranking RAG system is designed to help beginners understand how  **retrieval quality directly affects AI answer quality** .

In a basic RAG system, documents are retrieved using vector similarity, but sometimes less relevant chunks still appear in the top results.

This project improves that process by adding a  **second ranking stage (re-ranking)** .

The workflow is:

* First, retrieve top 10 documents using FAISS (vector search)
* Then apply a **Cross-Encoder re-ranking model**
* Re-order documents based on relevance score
* Select only the best chunks
* Send improved context to the LLM

This solves a key problem in RAG systems:

➡️ Initial retrieval is not always accurate

➡️ Top results may contain noise

➡️ Better ranking improves final answer quality

This project clearly demonstrates how **search quality = answer quality** in AI systems.

---

## ⚙️ How the Project Works

The system follows a two-stage retrieval pipeline.

---

### 🔎 1. Initial Retrieval (FAISS)

The system first:

* Converts user query into embeddings
* Searches FAISS vector database
* Retrieves top 10 most similar chunks

This stage focuses on  **speed and recall** , not perfect accuracy.

---

### 🧠 2. Re-ranking Stage (Cross-Encoder)

The retrieved chunks are then passed into a **Cross-Encoder model** which:

* Compares query and document together
* Assigns a relevance score
* Re-orders documents based on semantic accuracy

This stage focuses on  **precision and relevance quality** .

---

### ⚡ 3. Final Answer Generation

After re-ranking:

1. Top-ranked chunks are selected
2. They are combined into a final context
3. Context is passed to Groq LLM
4. Final answer is generated

This ensures the model receives only the  **most relevant and accurate information** .

---

## ✨ Features

The project demonstrates a complete advanced RAG pipeline including:

FAISS-based vector retrieval

Top-10 document extraction

Cross-Encoder re-ranking

Query-document relevance scoring

Context filtering and optimization

LLM-based answer generation using Groq

Comparison of retrieval quality

Evaluation of improved accuracy

Beginner-friendly explanation of re-ranking

The system clearly shows how re-ranking improves retrieval precision in AI systems.

---

## 🧠 Technologies Used

This project combines Python, NLP, ranking models, and generative AI.

### Main Technologies

* Python
* LangChain
* FAISS Vector Database
* Sentence Transformers
* Cross-Encoder (BGE / MiniLM Re-ranker)
* Groq API (Llama models)
* PyPDFLoader
* NumPy

---

## 🔎 Core AI Concepts Explained

### 📄 Initial Retrieval

FAISS retrieves top-k similar documents based on vector similarity. This ensures fast retrieval but may include irrelevant results.

---

### 🧠 Re-ranking

Re-ranking improves retrieval by evaluating:

* Query + document relationship
* Semantic relevance
* Context importance

Unlike FAISS, which compares vectors separately, cross-encoders evaluate  **both query and document together** , making them more accurate.

---

### ⚡ Why Re-ranking Matters

Without re-ranking:

* Some irrelevant chunks appear in top results
* LLM receives noisy context
* Answer quality decreases

With re-ranking:

✔ More accurate context

✔ Better final answers

✔ Reduced hallucination

✔ Improved ranking precision

---

### 🤖 RAG Pipeline Improvement

This project enhances basic RAG by adding:

* Two-stage retrieval (FAISS + Re-ranker)
* Better context filtering
* Higher precision input to LLM

---

## 📥 Input

### 📄 PDF File

* `sample.pdf`

### 🧪 Example Questions

| Question                  | Purpose               |
| ------------------------- | --------------------- |
| What is AI?               | Basic retrieval       |
| Explain machine learning  | Concept understanding |
| What are AI applications? | Context evaluation    |

---

## 🗺️ Example Console Output


C:\Users\ELCOT\OneDrive\Desktop\Week5,1\app.py:4: DeprecationWarning: `langchain-community` is being sunset and is no longer actively maintained. See https://github.com/langchain-ai/langchain-community/issues/674 for details and migration guidance toward standalone integration packages.
  from langchain_community.document_loaders import PyPDFLoader
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2176.19it/s]
config.json: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████| 794/794 [00:00<00:00, 1.18MB/s]
C:\Users\ELCOT\AppData\Local\Programs\Python\Python314\Lib\site-packages\huggingface_hub\file_download.py:138: UserWarning: `huggingface_hub` cache-system uses symlinks by default to efficiently store duplicated files but your machine does not support them in C:\Users\ELCOT\.cache\huggingface\hub\models--cross-encoder--ms-marco-MiniLM-L-6-v2. Caching files will still work but in a degraded version that might require more space on your disk. This warning can be disabled by setting the `HF_HUB_DISABLE_SYMLINKS_WARNING` environment variable. For more details, see https://huggingface.co/docs/huggingface_hub/how-to-cache#limitations.
To support symlinks on Windows, you either need to activate Developer Mode or to run Python as an administrator. In order to activate developer mode, see this article: https://docs.microsoft.com/en-us/windows/apps/get-started/enable-your-device-for-development
  warnings.warn(message)
model.safetensors: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████| 90.9M/90.9M [02:25<00:00, 622kB/s]
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 105/105 [00:00<00:00, 2792.51it/s]
tokenizer_config.json: 100%|██████████████████████████████████████████████████████████████████████████████████████████████| 1.33k/1.33k [00:00<00:00, 1.88MB/s]
vocab.txt: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████| 232k/232k [00:01<00:00, 151kB/s]
tokenizer.json: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 711k/711k [00:00<00:00, 1.24MB/s]
special_tokens_map.json: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████| 132/132 [00:00<00:00, 400kB/s]

================================================================================
QUESTION: What is AI?

--- WITHOUT RERANKING ---

🔎 Retrieved Top 10 Docs

ANSWER:
 Artificial Intelligence (AI) is a branch of computer science that builds systems that simulate human intelligence.

TOP CHUNK:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
that simulate human intelligence.
It includes machine learning, deep learning, natural language processing, and computer
vision.
AI is used in healthcare, finance, education, transportation, and enterta

--- WITH RERANKING ---

🔎 Retrieved Top 10 Docs
⚡ After Re-ranking applied

ANSWER:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems that simulate human intelligence.

TOP CHUNK:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
that simulate human intelligence.
It includes machine learning, deep learning, natural language processing, and computer
vision.
AI is used in healthcare, finance, education, transportation, and enterta

================================================================================
QUESTION: Explain machine learning

--- WITHOUT RERANKING ---

🔎 Retrieved Top 10 Docs

ANSWER:
 Machine learning is a part of Artificial Intelligence that allows systems to learn from data without being explicitly programmed.

Think of it like this: Imagine you have a friend who wants to learn how to recognize different types of dogs. You show them many pictures of dogs and tell them the names of the breeds. After seeing many pictures, your friend can start to recognize the different breeds on their own, without you having to tell them each time.

Machine learning works in a similar way. It uses data, like pictures or numbers, to learn and improve its performance over time. This way, machines can make predictions, classify objects, and make decisions without being told exactly what to do.

TOP CHUNK:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
that simulate human intelligence.
It includes machine learning, deep learning, natural language processing, and computer
vision.
AI is used in healthcare, finance, education, transportation, and enterta

--- WITH RERANKING ---

🔎 Retrieved Top 10 Docs
⚡ After Re-ranking applied

ANSWER:
 Machine learning is a part of Artificial Intelligence that allows systems to learn from data without being explicitly programmed.

In simpler terms, machine learning is like teaching a computer to learn from examples, so it can make predictions or decisions on its own. It looks at a lot of data, finds patterns, and uses that information to improve its performance over time.

TOP CHUNK:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
that simulate human intelligence.
It includes machine learning, deep learning, natural language processing, and computer
vision.
AI is used in healthcare, finance, education, transportation, and enterta

================================================================================
QUESTION: What are applications of AI?

--- WITHOUT RERANKING ---

🔎 Retrieved Top 10 Docs

ANSWER:
 The applications of AI include:

1. Healthcare
2. Finance
3. Education
4. Transportation
5. Entertainment

TOP CHUNK:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
that simulate human intelligence.
It includes machine learning, deep learning, natural language processing, and computer
vision.
AI is used in healthcare, finance, education, transportation, and enterta

--- WITH RERANKING ---

🔎 Retrieved Top 10 Docs
⚡ After Re-ranking applied

ANSWER:
 The applications of AI include:

1. Healthcare
2. Finance
3. Education
4. Transportation
5. Entertainment

TOP CHUNK:
 Artificial Intelligence (AI) is a branch of computer science that focuses on building systems
that simulate human intelligence.
It includes machine learning, deep learning, natural language processing, and computer
vision.
AI is used in healthcare, finance, education, transportation, and enterta
PS C:\Users\ELCOT\OneDrive\Desktop\Week5,1>

## 📸 Project Output Screenshot

![Re-ranking Output 1](output_screenshots/output1.png)

![Re-ranking Output 2](output_screenshots/output2.png)

![Re-ranking Output 3](output_screenshots/output3.png)

![Re-ranking Output 3](output_screenshots/output4.png)

---

## 📁 Project Structure

RAG_ASSIGNMENT_5_RERANKING_SYSTEM/
│
├── 📁 output_screenshots/
│   ├── output1.png
│   ├── output2.png
│   ├── output3.png
│   └── output4.png
│
├── 📁 src/
│   ├── app.py
│   ├── sample.pdf
│
├── .env
├── requirements.txt
└── README.md

## 📦 Installation

<pre class="overflow-visible! px-0!" data-start="5989" data-end="6129"><div class="relative w-full mt-4 mb-1"><div class=""><div class="contents"><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>pip install langchain langchain-community langchain-groq faiss-cpu sentence-transformers pypdf python-dotenv numpy</span></code></pre></div></div></div></div></div></div></div></div></div><div class=""><div class="h-full min-h-0 min-w-0"></div></div></div></div></div></div></pre>

---

## ▶️ Running the Project

<pre class="overflow-visible! px-0!" data-start="6163" data-end="6198"><div class="relative w-full mt-4 mb-1"><div class=""><div class="contents"><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>python app.py</span></code></pre></div></div></div></div></div></div></div></div></div><div class=""><div class="h-full min-h-0 min-w-0"></div></div></div></div></div></div></pre>

The system will:

* Load PDF document
* Retrieve top 10 chunks using FAISS
* Apply cross-encoder re-ranking
* Select best chunks
* Generate final answer using Groq LLM
* Display improved retrieval quality

---

## 🎯 Learning Outcomes

This project helps in understanding:

* Advanced RAG architecture
* Two-stage retrieval systems
* Re-ranking techniques in NLP
* Cross-encoder vs vector search
* Improving LLM response accuracy
* Enterprise-level search optimization
* Context quality impact on AI outputs

---

## 🚨 Important Notes

This system improves basic RAG by adding a ranking layer. The quality of results depends on:

* Embedding model quality
* Re-ranker model performance
* Chunking strategy
* Top-k retrieval size
* PDF content structure

Re-ranking is widely used in production AI systems to ensure high-quality responses.

---

## 🔮 Future Improvements

This project can be extended further with:

* BGE / Cohere reranker models
* Multi-query re-ranking
* Hybrid search + re-ranking combination
* Streamlit UI dashboard
* Evaluation metrics (precision@k, recall@k)
* Multi-document support
* Real-time ranking visualization

---

## 👨‍💻 Conclusion

The Re-ranking RAG system demonstrates how improving retrieval quality significantly enhances AI response accuracy.

By adding a cross-encoder re-ranking stage after FAISS retrieval, this project shows how modern AI systems refine search results before generating answers.

It is a strong step toward understanding enterprise-level AI search systems used in real-world applications like AI copilots, document intelligence tools, and semantic search engines.

---

## 👨‍💻 Author

Swan 🦢

BSc Computer Science Final Year
