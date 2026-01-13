from socket import *
import threading

def portScanner(target,port):
    s=socket(AF_INET,SOCK_STREAM)
    portExaminer=s.connect_ex((target,port))
    if portExaminer==0:
        print("port ",port,": OPEN")
target=input("Enter the target ip address: ")
print("The examning have been started")
for i in range(1,500):
    myThread=threading.Thread(target=portScanner,args=(target,i))
    myThread.start()
myThread.join()
print("These are all the open ports...")