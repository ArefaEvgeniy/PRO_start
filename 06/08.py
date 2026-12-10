import asyncio


async def parse_params(future):
    print("Parsing parameters...")
    await asyncio.sleep(1)
    print("Parameters parsed.")
    params = {"param1": "value1", "param2": "value2"}
    future.set_result(params)
    print("Parameters set in future.")


async def fetch_data(future):
    print("Waiting for parameters...")
    params = await future
    print(f"Parameters received: {params}")
    await asyncio.sleep(2)
    print("Data fetched.")


async def main():
    print("Starting main")
    future = asyncio.Future()
    print("Future created")
    asyncio.create_task(parse_params(future))
    print("Parce params task scheduled")
    await fetch_data(future)
    print("Main completed")


asyncio.run(main())
