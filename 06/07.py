import asyncio


async def parse_params():
    print("Parsing parameters...")
    await asyncio.sleep(1)
    print("Parameters parsed.")
    return {"param1": "value1", "param2": "value2"}


async def fetch_data():
    print("Waiting for parameters...")
    params = await asyncio.create_task(parse_params())
    print(f"Parameters received: {params}")
    await asyncio.sleep(2)
    print("Data fetched.")


asyncio.run(fetch_data())
