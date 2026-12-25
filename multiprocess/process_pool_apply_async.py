import multiprocessing
import time

def task(x):
    time.sleep(0.5)
    return x * 10

if __name__ == '__main__':
    with multiprocessing.Pool(processes=3) as pool:
        tasks = []
        for i in range(5):
            async_res = pool.apply_async(task, args=(i, ))
            tasks.append(async_res)

        final_results = [res.get() for res in tasks]

    print(f"异步任务执行结果：{final_results}")