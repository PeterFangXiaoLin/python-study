import multiprocessing

def pipe_child(conn):
    # 子进程发送数据
    conn.send("子进程消息1")
    print(f"子进程收到数据：{conn.recv()}")
    conn.close()

if __name__ == '__main__':
    parent_conn, child_conn = multiprocessing.Pipe()
    p = multiprocessing.Process(target=pipe_child, args=(child_conn,))
    p.start()

    print(f"主进程收到：{parent_conn.recv()}")
    parent_conn.send("主进程回复消息")
    p.join()