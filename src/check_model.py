
from config import GROQ_API_KEY, MODEL_NAME
import asyncio 
from groq import AsyncGroq

client = AsyncGroq(api_key=GROQ_API_KEY)

async def main():
    models = await client.models.list()

    for model in models.data:
        print(model.id)

asyncio.run(main())