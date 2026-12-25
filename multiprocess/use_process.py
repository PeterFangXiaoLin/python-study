import multiprocessing
from multiprocessing import Process
import time

def task(name, delay):
    print(f"子进程 {name} 启动，PID: {multiprocessing.current_process().pid}")
    time.sleep(delay)
    print(f"子进程 {name} 执行完毕")

print(f"main函数外进程PID: {multiprocessing.current_process().pid}"
      f"__name__: {__name__}")

# Windows 系统必须把进程启动代码放入 if __name__ == '__main__':，否则无限递归创建进程
if __name__ == '__main__':
    print(f"主进程PID: {multiprocessing.current_process().pid}")
    # 创建子进程
    p1 = Process(target=task, args=("p1", 2))
    p2 = Process(target=task, kwargs={
        "name": "p2",
        "delay": 1
    })

    # 启动子进程
    p1.start()
    p2.start()

    # 等待
    p1.join()
    p2.join()

    print(f"主进程退出")
