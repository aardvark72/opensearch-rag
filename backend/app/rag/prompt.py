def build_rag_prompt(question: str, context: str) -> str:
    return f"""You are a helpful assistant.
Answer using only the context below.
If the answer is not in the context, say you do not know.

Context:
{context}

Question:
{question}

Answer with short citations like [chunk 1]."""
