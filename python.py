import threading
def multithread():
    print("welcome")
t=threading.Thread(target=multithread)
t.start()
t.join()