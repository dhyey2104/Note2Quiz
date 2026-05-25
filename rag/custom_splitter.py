import re

from langchain_core.documents import Document
# -----------------------------------
# CUSTOM QUESTION-ANSWER SPLITTER
# -----------------------------------

def split_qa_documents(documents):

    all_chunks = []

    for doc in documents:

        text = doc.page_content

        # Split using question numbering
        splits = re.split(r"\n\s*\d+\.", text)

        for split in splits:

            split = split.strip()

            if len(split) < 50:
                continue

            chunk = Document(
                page_content=split
            )

            all_chunks.append(chunk)

    return all_chunks