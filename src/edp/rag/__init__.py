"""Small RAG over public Energi Data Service dataset documentation.

Retrieval is hybrid: BM25 (exact words, dataset and column names) and dense
embeddings (intfloat/multilingual-e5-small, so a Danish question can find an
English passage), merged with reciprocal rank fusion. Answers come from a free
LLM (Groq) when GROQ_API_KEY is set; otherwise the endpoint returns the
retrieved passages with their sources and says that no model was used.
"""
