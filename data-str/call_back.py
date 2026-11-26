def callback(num):
    # global count
    num -= 1
    if num == 0:
        print("Count reached zero. Stopping execution.")
        return
    print("Callback function executed. count", num)
    callback(num)
    print("Callback function executed. count", num)

callback(3)