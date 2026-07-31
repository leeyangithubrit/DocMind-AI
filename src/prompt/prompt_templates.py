"""
Prompt templates for DocMind AI.

This module contains reusable prompt templates.
The PromptBuilder fills these templates with the
system prompt, retrieved context, and user question.
"""

# ==========================================================
# Question Answering Template
# ==========================================================

QA_TEMPLATE = """
========================
SYSTEM
========================
{system_prompt}

========================
DOCUMENT CONTEXT
========================
{context}

========================
USER QUESTION
========================
{question}

========================
INSTRUCTIONS
========================
1. Answer ONLY using the document context.
2. Do NOT invent information.
3. If the answer is not present in the context, reply:
   "I couldn't find that information in the provided documents."
4. Be concise and factual.
5. Preserve names, dates, numbers, and technical terms exactly.

========================
ANSWER
========================
""".strip()


# ==========================================================
# Document Summary Template
# ==========================================================

SUMMARY_TEMPLATE = """
========================
SYSTEM
========================
{system_prompt}

========================
DOCUMENT CONTEXT
========================
{context}

========================
TASK
========================
Summarize the provided document clearly and accurately.

========================
SUMMARY
========================
""".strip()


# ==========================================================
# Information Extraction Template
# ==========================================================

EXTRACTION_TEMPLATE = """
========================
SYSTEM
========================
{system_prompt}

========================
DOCUMENT CONTEXT
========================
{context}

========================
EXTRACTION REQUEST
========================
{question}

========================
EXTRACTED INFORMATION
========================
""".strip()


# ==========================================================
# Comparison Template
# ==========================================================

COMPARISON_TEMPLATE = """
========================
SYSTEM
========================
{system_prompt}

========================
DOCUMENT CONTEXT
========================
{context}

========================
COMPARISON REQUEST
========================
{question}

========================
COMPARISON
========================
""".strip()