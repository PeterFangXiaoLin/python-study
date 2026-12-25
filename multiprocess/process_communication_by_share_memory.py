import multiprocessing

def add_num(share_list, lock, num):
    lock.acquire()
    try:
        share_list.append(num)
    finally:
        lock.release()

if __name__ == '__main__':
    manager = multiprocessing.Manager()
    share_data = manager.list()
    lock = multiprocessing.Lock()
    p_list = []
    for i in range(5):
        p = multiprocessing.Process(target=add_num, args=(share_data, lock, i))
        p.start()
        p_list.append(p)

    for p in p_list:
        p.join()

    print(f"最终共享列表数据：{share_data}")