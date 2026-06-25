import threading

def multithread(name):
    print(f"welcome {name}")

t = threading.Thread(target=multithread, args=("Muskan",))
t.start()
t.join()
