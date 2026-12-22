import asyncio, sys, os
import websockets

URL = "wss://curse-hardcopy-expert.ngrok-free.dev/"

async def main():
    proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    async with websockets.connect(URL, proxy=proxy, max_size=None, ping_interval=20) as ws:
        loop = asyncio.get_event_loop()
        async def stdin_to_ws():
            while True:
                data = await loop.run_in_executor(None, sys.stdin.buffer.read1, 65536)
                if not data:
                    await ws.close()
                    return
                await ws.send(data)
        async def ws_to_stdout():
            async for msg in ws:
                if isinstance(msg, str):
                    msg = msg.encode()
                sys.stdout.buffer.write(msg)
                sys.stdout.buffer.flush()
        await asyncio.gather(stdin_to_ws(), ws_to_stdout())

asyncio.run(main())
