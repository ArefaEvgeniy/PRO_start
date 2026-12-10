import asyncio


async def parse_params(event, params_data):
    print("Parsing parameters...")
    await asyncio.sleep(1)
    print("Parameters parsed.")
    params_data["param1"] = {"value1": 99}
    event.set()  # Signal that parameters are ready
    print("Parameters set in future.")


async def fetch_data(event, params_data):
    print("Waiting for parameters...")
    await event.wait()  # Wait until parameters are ready
    print("Parameters are ready.")
    params = params_data.get("param1", {})
    print(f"Parameters received: {params}")
    await asyncio.sleep(2)
    print("Data fetched.")


async def main():
    print("Starting main")
    event = asyncio.Event()
    params_data = {}
    print("Event created")
    asyncio.create_task(parse_params(event, params_data))
    print("Parce params task scheduled")
    await fetch_data(event, params_data)
    print("Main completed")


asyncio.run(main())
