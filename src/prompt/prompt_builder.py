from config.logger import logger

from src.domain.chunk import DocumentChunk
from src.prompt.prompt_templates import QA_TEMPLATE
from src.prompt.system_prompt import SYSTEM_PROMPT


class PromptBuilder:
    """
    Builds prompts for the LLM using the retrieved
    document chunks and the user's question.
    """

    def __init__(
        self,
        system_prompt: str = SYSTEM_PROMPT,
        template: str = QA_TEMPLATE,
    ):
        self.system_prompt = system_prompt
        self.template = template

    def build_prompt(
        self,
        question: str,
        chunks: list[DocumentChunk],
    ) -> str:
        """
        Build the final prompt for the LLM.
        """

        logger.info("Building prompt.")

        context = self._build_context(chunks)

        prompt = self.template.format(
            system_prompt=self.system_prompt,
            context=context,
            question=question,
        )

        logger.info("Prompt built successfully.")

        return prompt

    def _build_context(
        self,
        chunks: list[DocumentChunk],
    ) -> str:
        """
        Convert retrieved document chunks into
        a clean, structured context for the LLM.
        """

        if not chunks:
            logger.warning("No document chunks available for prompt building.")
            return "No relevant document context found."

        logger.info(f"Formatting {len(chunks)} retrieved chunks.")

        context_sections = []
        total_chunks = len(chunks)

        for index, chunk in enumerate(chunks, start=1):

            page_number = chunk.metadata.get("page", "Unknown")

            section = f"""
================================================================================
Chunk {index} of {total_chunks}

Source : {chunk.source_document}
Page   : {page_number}

--------------------------------------------------------------------------------

{chunk.text.strip()}
""".strip()

            context_sections.append(section)

        return "\n\n".join(context_sections)