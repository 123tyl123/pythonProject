
# 本程序功能：给定八数码初态和目标态，程序按照盲目搜索之宽度优先搜索技术完成整个搜索过程并显示搜索路径。
# 本程序提供的八数码输入方式有三种：（1）直接指定初态和终态；（2）随机产生初态（或终态）；（3）键盘输入初态（或终态）
'''
一、BFS（宽度优先搜索）
基本思想是优先搜索当前顶点的所有邻接结点。
基本步骤：
①建立只含有初始节点S的搜索图G，把S放到open表中；
②建立closed表，其初始值为空表；
③若open表是空表，则失败退出；
④选择open表中第一个节点，把它从open表移出并放进closed表中，称此节点为当前节点；
⑤若当前节点为目标节点，则有解并成功退出。
⑥扩展当前节点，并把子节点放到open表的后面。

二、DFS（深度优先搜索）：
基本步骤：
①建立只含有初始节点S的搜索图G，把S放到open表中；
②建立closed表，其初始值为空表；
③若open表是空表，则失败退出；
④选择open表中第一个节点，把它从open表移出并放进closed表中，称此节点为当前节点；
⑤若当前节点为目标节点，则有解并成功退出。
⑥扩展当前节点，并把子节点放到open表的前面。

三、A*算法
在搜索过程的步骤中，加入估价函数f(n)=g(n)+h(n)对open表中的节点进行排序，则该搜索算法为A*算法。
g(n)：从初始节点到当前节点的层数。
h(n)：启发函数，当前节点对比目标节，错误数字的个数（可能使用错误位置的曼哈顿位置会更好些）。

程序使用的估计函数是f(n)=h(n)，h(n)在此处是当前状态与目标状态数字相同的个数，并且我以相同个数最多的排序在最前面。（即错误数字个数最少的反面）

'''

import random  # 引入导包

#修改空格的索引，方便接下来不同状态之间的交换
def move(str,index):
    if str=='up':
        return index-3
    if str=='dowm':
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
    #open.append(p)             #BFS与DFS区别之处就在此！如果改为：open.insert(0,p)，则就是DFS算法了
    open.insert(0,p)          #DFS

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
       b = move('dowm', a)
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
        if start==goal:
            print('初始状态即为解!')
            break
        if len(open)==0:
            print('未找到解')
            break
        else:
            this=open.pop(0)     ##取Open表中的第一个节点（这里是路径）
            if len(this)>9*8*7*6*5*4*3*2:
                break
            serchp+=1            #搜索次数加一
            close.append(this)   #节点放入Close表尾部
            if this[0]==goal:    #判断从Open表中取出的节点（即路径列表中的第一个元素）是否为 目标节点？
                print('搜索成功')
                print('共创建{}个结点，共搜索{}个结点,共{}步'.format(creatp,serchp,len(this)-1))
                for i in this[::-1]:     #输出整个搜索路径
                    out(i)
                exit()

            creatp = expandnode(this , creatp)     ## 扩展节点

            #arrangeopen()                          ##对A*算法，则加此句
           