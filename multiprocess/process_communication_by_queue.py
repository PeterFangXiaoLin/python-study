import multiprocessing
import time

def producer(q):
    """
    生产者：向队列写数据
    :param q:
    :return:
    """
    for i in range(10):
        q.put(f"数据{i}")
        print(f"生产者写入：数据{i}")
        time.sleep(0.05)
    q.put("end")
    print("生产者进程结束")

def consumer(q):
    """
    消费者从队列中取数据
    :param q:
    :return:
    """
    while True:
        data = q.get()
        if data == "end":
            break
        print(f"消费者读取：{data}")
        time.sleep(0.1)
    print("消费者进程结束")

if __name__ == '__main__':
    # 创建队列
    q = multiprocessing.Queue(maxsize=10)
    # 创建生产者进程
    p_pro = multiprocessing.Process(target=producer, args=(q,))
    # 创建消费者进程
    p_con = multiprocessing.Process(target=consumer, args=(q,))
    # 启动两个进程
    p_pro.start()
    p_con.start()
    # 等待
    p_pro.join()
    p_con.join()
