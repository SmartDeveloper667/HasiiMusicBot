import aiohttp

API_URL = "https://smart-music-api-production.up.railway.app"

async def check_api():
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{API_URL}/health") as response:
            return await response.json()

async def search_api(query):
    async with aiohttp.ClientSession() as session:
        async with session.get(
            f"{API_URL}/search",
            params={"query": query}
        ) as response:
            return await response.json()
