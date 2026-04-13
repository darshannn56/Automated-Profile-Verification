import asyncio
import aiohttp

async def check_platform(session, url, username):
    target = url.format(username)
    try:
        async with session.get(target) as response:
            if response.status == 200:
                print(f"[+] Found: {target}")
    except:
        pass

async def main(username):
    platforms = {
        "GitHub": "https://github.com/{}",
        "Twitter": "https://twitter.com/{}",
        "Instagram": "https://instagram.com/{}",
        "Reddit": "https://reddit.com/user/{}"
    }
    async with aiohttp.ClientSession() as session:
        tasks = [check_platform(session, url, username) for url in platforms.values()]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    user = input("Enter username to track: ")
    asyncio.run(main(user))
