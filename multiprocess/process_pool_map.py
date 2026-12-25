import multiprocessing
import time

def calc_power(num):
    res = num ** 2
    time.sleep(0.3)
    print(f'计算 {num}² = {res}')
    return res

if __name__ == '__main__':
    # 获取cpu 核数
    core_count = multiprocessing.cpu_count()
    print(f'本机中CPU核心数为: {core_count}')

    # 创建进程池，进程数=cpu核心数
    with multiprocessing.Pool(processes=core_count) as pool:
        data_list = [1,2,3,4,5,6,7,8,9,10]
        result = pool.map(calc_power, data_list)

    print(f"所有进程执行结果：{result}")