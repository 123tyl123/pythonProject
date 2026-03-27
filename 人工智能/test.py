import random  # 引入导包

# 调试用：打印搜索过程
def debug_print(msg, level="INFO"):
    """level: INFO, WARNING, ERROR"""
    prefix = f"[{level}]"
    print(f"{prefix} {msg}")

# 打印节点状态
def print_node(node, label=""):
    fmt = "\n".join([f"{node[i]:2d} {node[i+1]:2d} {node[i+2]:2d}" 
                     for i in range(0, 9, 3)])
    print(f"{label}\n{fmt}\n")

#修改空格的索引，方便接下来不同状态之间的交换
def move(str,index):
    if str=='up':
        return index-3
    if str=='down':
        return index+3
    if str=='left':
        return  index-1
    if str=='right':
        return index+1

#生成新的结点并且记录搜索路径
def path(array1,array2):
    p=array1[:]                #记录当前路径（倒序表示,是一个列表，其元素是节点）
    p.insert(0,array2)         #在当前路径上插入新扩展的节点
    for i in close:            #判断扩展的节点是否已经处理过
        if i[0] == p[0]:
             return False
    # open.append(p)             #BFS与DFS区别之处就在此！如果改为：open.insert(0,p)，则就是DFS算法了
    open.insert(0,p)          #DFS
    # open.append(p) 
    return True

#输出搜索路径
def out(list):
    for j in range(len(list)):
        if j % 3 == 0:
            print('\t')
        print(list[j], end=' ')
    print('\t')

#判断8数码逆序的奇偶性
#若两个状态的逆序奇偶性相同，则可相互到达，否则不可相互到达
def issolution(array):
    num = 0
    for i in range(len(array) - 1):
        for j in range(i + 1, len(array)):
            if array[i] == 0 or array[j] == 0:
                continue
            if array[i] < array[j]:
                num += 1
    return num%2


#随机生成初始状态
def rand(list):
    a = random.randint(0, 8)
    list.append(a)
    for i in range(8):
        i = random.randint(0, 8)
        while 1:
            if i not in list:
                list.append(i)
                break
            else:
                i = random.randint(0, 8)


###上，下，左，右扩展结点
def expandnode(this , creatp):

    if this[0].index(0)>2 :
       node=this[0].copy()
       a=this[0].index(0)
       b=move('up',a)
       node[a],node[b]=node[b],node[a]
       path(this, node)
       creatp += 1      #创建节点次数加一

    if this[0].index(0) < 6 :
       node = this[0].copy()
       a = this[0].index(0)
       b = move('down', a)
       node[a],node[b]=node[b],node[a]
       path(this, node)
       creatp += 1

    if this[0].index(0) != 0 and this[0].index(0) != 3 and this[0].index(0) != 6:
       node = this[0].copy()
       a = this[0].index(0)
       b = move('left', a)
       node[a],node[b]=node[b],node[a]
       path(this, node)
       creatp+= 1

    if this[0].index(0) != 2 and this[0].index(0) != 5 and this[0].index(0) != 8:
       node = this[0].copy()
       a = this[0].index(0)
       b = move('right', a)
       node[a],node[b]=node[b],node[a]
       path(this, node)
       creatp += 1

    return creatp

#A*算法涉及的估计函数，与目标结点对比，返回当前数码与目标数码相同位置的个数
def hx(current):
    count=0
    #goal = [1, 2, 3, 8, 0, 4, 7, 6, 5]
    for i in range(len(current)):
        if current[i]==goal[i]:
            count+=1
    return count

#A*算法涉及的重排open表，即对与目标数码结点相同个数最多的数码结点放到open表最前面
def arrangeopen():
     for i in range(len(open)-1):
         for j in range(i+1,len(open)):
            if hx(open[i][0])<hx(open[j][0]):
               open[i],open[j]=open[j],open[i]


if __name__=="__main__":

    #start=[]
    #rand(start)
    #out(start)
    #orgin=input(">>").split()    #以空格分离，自行输出8数码初始状态
    #start=[int(x) for x in orgin]
    #print(start)
    start=[2,8,3,1,6,4,7,0,5]
    #start = [2, 8, 3, 1, 0, 4, 7, 5, 6]  #无解示例
    goal = [1, 2, 3, 8, 0, 4, 7, 6, 5]
    #如果初态和终态的逆序奇偶性不同则无解
    if issolution(start) != issolution(goal):
        print('该始末状态的8数码无解')
        exit()
    open=[]                 ##初始化列表，其元素是路径（倒序表示）！
    close=[]                ##初始化列表，其元素是节点扩展后所在路径（倒序表示）！
    creatp=serchp=step=0
    open.append([start])    ##初始化，节点进入Open表。注意需要加括号“[]”!
    while 1:
      if start == goal:
        print('初始状态即为解!')
        break
    
      if len(open) == 0:
        print('未找到解')
        break
    
    # 【调试点】显示open表和close表的大小
      debug_print(f"Open表大小: {len(open)}, Close表大小: {len(close)}")
    
      this = open.pop(0)
    
    # 【调试点】显示当前处理的节点
      if serchp % 100 == 0:  # 每100步打印一次
        print_node(this[0], f"处理节点 #{serchp}")
    
      if len(this) > 9*8*7*6*5*4*3*2:
        debug_print("搜索深度过大，停止", "WARNING")
        break
    
      serchp += 1
      close.append(this)
    
      if this[0] == goal:
        print('搜索成功')
        print('共创建{}个结点，共搜索{}个结点,共{}步'.format(creatp,serchp,len(this)-1))
        for i in this[::-1]:
            out(i)
        exit()
    
      creatp = expandnode(this, creatp)     ## 扩展节点

      arrangeopen()                          ##对A*算法，则加此句
