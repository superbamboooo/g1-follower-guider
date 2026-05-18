"""Small retrieval engine for facility knowledge documents."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .schemas import Evidence

TOKEN_RE = re.compile(r"[a-z0-9]+")
HEADING_RE = re.compile(r"^##\s+(?P<doc_id>[A-Z]-\d{3})\s+(?P<title>.+)$")


def tokenize(text: str) -> set[str]:
    """Return normalized word tokens for simple lexical retrieval."""

    return set(TOKEN_RE.findall(text.lower()))


@dataclass(frozen=True)
class Document:
    """A knowledge-base section with a stable source identifier."""

    id: str
    title: str
    text: str


class KnowledgeBase:
    """In-memory document store with deterministic lexical search."""

    def __init__(self, documents: list[Document]):
        self.documents = documents
        self._token_cache = {
            document.id: tokenize(f"{document.title} {document.text}")
            for document in documents
        }

    @classmethod
    def from_markdown(cls, path: str | Path) -> "KnowledgeBase":
        """Load documents from markdown sections headed like `## P-001 Title`."""

        markdown = Path(path).read_text(encoding="utf-8")
        documents: list[Document] = []
        current_id: str | None = None
        current_title = ""
        current_lines: list[str] = []

        for line in markdown.splitlines():
            match = HEADING_RE.match(line)
            if match:
                if current_id is not None:
                    documents.append(
                        Document(current_id, current_title, "\n".join(current_lines).strip())
                    )
                current_id = match.group("doc_id")
                current_title = match.group("title")
                current_lines = []
            elif current_id is not None:
                current_lines.append(line)

        if current_id is not None:
            documents.append(Document(current_id, current_title, "\n".join(current_lines).strip()))

        if not documents:
            raise ValueError(f"No knowledge sections found in {path}")
        return cls(documents)

    def get(self, document_id: str) -> Document | None:
        """Return one document by id."""

        return next((document for document in self.documents if document.id == document_id), None)

    def search(self, query: str, top_k: int = 3, preferred_ids: tuple[str, ...] = ()) -> tuple[Evidence, ...]:
        """Retrieve the most relevant evidence snippets for a query."""

        query_tokens = tokenize(query)
        ranked: list[tuple[float, Document]] = []

        for document in self.documents:
            overlap = len(query_tokens & self._token_cache[document.id])
            preferred_bonus = 2.5 if document.id in preferred_ids else 0.0
            score = overlap + preferred_bonus
            if score > 0:
                ranked.append((score, document))

        ranked.sort(key=lambda item: (-item[0], item[1].id))
        evidence: list[Evidence] = []
        for score, document in ranked[:top_k]:
            snippet = " ".join(document.text.split())
            evidence.append(Evidence(document.id, snippet[:260], float(score)))
        return tuple(evidence)
