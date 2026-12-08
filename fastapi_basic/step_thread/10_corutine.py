import asyncio, time
import threading

async def producer(q: asyncio.Queue, n: int) -> None:
    for i in range(1, n + 1):
        await q.put(f"메일{i}")


async def consumer(q: asyncio.Queue, name: str) -> None:
    while True:
        item = await q.get()                 # 비어 있으면 기다리는 동안 다른 코루틴에 양보
        await asyncio.sleep(0.3)             # 메일 발송 (I/O 흉내)
        print(f"  {name}: {item} ({asyncio.current_task().get_name()}) 발송  (쓰레드: {threading.current_thread().name}, 활성 쓰레드 수: {threading.active_count()})")
        q.task_done()


async def main() -> None:
    q: asyncio.Queue = asyncio.Queue(maxsize=5)
    workers = [asyncio.create_task(consumer(q, f"워커{i}")) for i in range(1, 4)]
    start = time.perf_counter()
    await producer(q, 6)
    await q.join()                           # 모두 처리될 때까지
    for w in workers:
        w.cancel()                           # 무한 반복 워커 종료
    await asyncio.gather(*workers,return_exceptions=True)
    print(f"  메일 6통 · 워커 3개 → {time.perf_counter() - start:.2f}초")


asyncio.run(main())