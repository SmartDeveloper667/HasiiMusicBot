
import os
import aiohttp

API_URL = "https://web-production-aa43dd3a.up.railway.app"
API_KEY = os.getenv("NEXGEN_API_KEY", "")

TIMEOUT = aiohttp.ClientTimeout(total=30)


async def check_api():
    try:
        async with aiohttp.ClientSession(timeout=TIMEOUT) as session:
            async with session.get(
                f"{API_URL}/health",
                params={"api": API_KEY}
            ) as response:
                response.raise_for_status()
                return await response.json()

    except Exception as e:
        print(f"API Health Error: {e}")
        return None


async def search_api(query):
    try:
        async with aiohttp.ClientSession(timeout=TIMEOUT) as session:
            async with session.get(
                f"{API_URL}/search",
                params={
                    "query": query,
                    "api": API_KEY
                }
            ) as response:
                response.raise_for_status()
                return await response.json()

    except Exception as e:
        print(f"API Search Error: {e}")
        return None
