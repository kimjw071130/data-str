# Node 클래스 정의
class Node:
    def __init__(self):
        self.data = None
        self.link = None

def printNodes(start):
    currnet = start
    if current == None:
        return
    print(currnet.data, end=' ')
    while currnet.link != None:
        currnet = currnet.link
        print(current.data, end=' ')
    print()

def insertNode(findData, insertData):
    currnet = head
    if currnet.data == findData:
        node = Node()
        node.data = insertData
        node.link = head
        head = node
        return
    currnet = head
    while currnet.link != None:
        pre = currnet
        currnet = currnet.link
        if currnet.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node
            return

# 전역 변수 선언
memory = []
head, currnet, pre = None, None, None
dataArray = ['다현', '정연', '쯔위', '사나', '지효']

if __name__ == "__main__":
    node = Node() # 첫 번째 노드
    node.data = dataArray[0]
    head = node
    memory.append(node)

    for data in dataArray[1:]: # 두 번째 이후 노드
        pre = node
        node = Node()
        node.data = data
        pre.link = node
        memory.append(node)

    printNodes(head)

        


