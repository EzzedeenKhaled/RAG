from services.messages import save_message


async def stream_and_save(chat_id: str, stream_generator):
    yield f"CHAT_ID:{chat_id}\n"
    chunks = []

    async for chunk in stream_generator:
        chunks.append(chunk)
        yield chunk

    save_message("assistant", "".join(chunks), chat_id)