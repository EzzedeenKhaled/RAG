from qdrant_client.models import Filter, FieldCondition, MatchValue

from services.embeddings import get_openrouter_embeddings
from db.qdrant import qdrant_client, COLLECTION_NAME


def retrieve_contexts(
    question: str,
    chat_id: str,
    limit: int = 3
) -> list[str]:

    q_emb = get_openrouter_embeddings([question])[0]

    results = qdrant_client.query_points(
        collection_name=COLLECTION_NAME,
        query=q_emb,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="chat_id",
                    match=MatchValue(value=chat_id)
                )
            ]
        ),
        limit=limit
    )

    return [
        point.payload["text"]
        for point in results.points
        if point.payload and point.payload.get("text")
    ]