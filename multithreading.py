from threading import Thread
import time

class A(Thread):
    def run (self):
        for i in range(1,5):
            print("sinhgad")
            time.sleep(1)


class B(Thread):
    def run (self):
        for i in range(1,5):
            print("college")
            time.sleep(1)            


a1=A()
b1=B()
a1.start()
b1.start()            