"""

Implements extractive summarization using the TextRank algorithm.
This module avoids any end-to-end LLM usage and relies on classical
NLP techniques as required by the exam.
"""

from typing import List
import numpy as np
import networkx as nx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def generate_summary(
    sentences: List[str],
    top_n: int = 5
) -> List[str]:
    """
    Generates an extractive summary using TextRank.

    Args:
        sentences (List[str]): List of document sentences.
        top_n (int): Number of sentences to include in summary.

    Returns:
        List[str]: Selected summary sentences (original text).
    """
    print('Getting document summary for document..')
    # Guard condition for short documents
    if len(sentences) <= top_n:
        return sentences

    # Step 1: Vectorization using TF-IDF
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 1)
    )
    tfidf_matrix = vectorizer.fit_transform(sentences)

    # Step 2: Sentence similarity matrix
    similarity_matrix = cosine_similarity(tfidf_matrix)

    # Step 3: Graph construction
    graph = nx.from_numpy_array(similarity_matrix)

    # Step 4: Sentence ranking using PageRank
    scores = nx.pagerank(graph)

    # Step 5: Rank sentences by importance
    ranked_sentences = sorted(
        ((scores[i], s, i) for i, s in enumerate(sentences)),
        reverse=True
    )

    # Step 6: Select top-N sentences
    selected = ranked_sentences[:top_n]

    # Restore original order for readability
    selected_sorted = sorted(selected, key=lambda x: x[2])

    return [s for _, s, _ in selected_sorted]
