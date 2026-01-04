#导入numpy、pygame、sys库并进行python环境初始化
import numpy as np
import pygame
import sys

pygame.init()

#鼠标按下控制图片转换和程序关闭
def waitUntilClick():
    flag=1
    while flag:  
        for event in pygame.event.get():  
            # 当鼠标点击关闭按钮时终止程序
            if event.type == pygame.QUIT:    
                pygame.quit()  
                sys.exit()  
            # 当鼠标点击时跳出循环
            elif event.type == pygame.MOUSEBUTTONDOWN:  
                flag=0
                break

def waitUntilClose():
    while True:  
        for event in pygame.event.get():  
            # 当鼠标点击关闭按钮时终止程序
            if event.type == pygame.QUIT:    
                pygame.quit()  
                sys.exit()

#搭建“魔方展示”窗口
canvas=pygame.display.set_mode((800,600))
canvas.fill((0,0,0))
pygame.display.set_caption('魔方展示')

#存储6个旋转矩阵
Right=np.array([[0,0,1],[0,1,0],[-1,0,0]])
Up=np.array([[0,-1,0],[1,0,0],[0,0,1]])
Front=np.array([[1,0,0],[0,0,-1],[0,1,0]])
Left=np.array([[0,0,-1],[0,1,0],[1,0,0]])
Down=np.array([[0,1,0],[-1,0,0],[0,0,1]])
Behind=np.array([[1,0,0],[0,0,1],[0,-1,0]])
Array=[Right,Up,Front,Left,Down,Behind]

#创建Block类
class Block():
    #小块属性：abc三个面、xyz坐标以及矩阵、坐标、颜色
    def __init__(self,a,b,c,x,y,z):
        self.a=a
        self.b=b
        self.c=c
        self.x=x
        self.y=y
        self.z=z
        self.ar=np.array([[x,y,z]])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.color=(self.a,self.b,self.c)

    #在Block类中定义ab,bc,ac,Right,Left,Up,Down,Front,Behind共9个方法
    def ab(self):
        temp=self.a
        self.a=self.b
        self.b=temp
        self.color=(self.a,self.b,self.c)

    def bc(self):
        temp=self.b
        self.b=self.c
        self.c=temp
        self.color=(self.a,self.b,self.c)

    def ac(self):
        temp=self.a
        self.a=self.c
        self.c=temp
        self.color=(self.a,self.b,self.c)
        
    def Right(self):
        self.ar=np.dot(self.ar,Array[0])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.ab()

    def Up(self):
        self.ar=np.dot(self.ar,Array[1])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.bc()

    def Front(self):
        self.ar=np.dot(self.ar,Array[2])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.ac()

    def Left(self):
        self.ar=np.dot(self.ar,Array[3])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.ab()

    def Down(self):
        self.ar=np.dot(self.ar,Array[4])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.bc()

    def Behind(self):
        self.ar=np.dot(self.ar,Array[5])
        self.cn=(self.ar[0][0],self.ar[0][1],self.ar[0][2])
        self.ac()

#实例化1：将还原状态存储于Ori列表
a=Block('黄','红','绿',1,1,1)
b=Block('棱','红','绿',1,1,0)
c=Block('白','红','绿',1,1,-1)
d=Block('黄','红','棱',1,0,1)
e=Block('面','红','面',1,0,0)
f=Block('白','红','棱',1,0,-1)
g=Block('黄','红','蓝',1,-1,1)
h=Block('棱','红','蓝',1,-1,0)
i=Block('白','红','蓝',1,-1,-1)
j=Block('黄','棱','绿',0,1,1)
k=Block('面','面','绿',0,1,0)
l=Block('白','棱','绿',0,1,-1)
m=Block('黄','面','面',0,0,1)
n=Block('白','面','面',0,0,-1)

o=Block('黄','棱','蓝',0,-1,1)
p=Block('面','面','蓝',0,-1,0)
q=Block('白','棱','蓝',0,-1,-1)
r=Block('黄','橙','绿',-1,1,1)
s=Block('棱','橙','绿',-1,1,0)
t=Block('白','橙','绿',-1,1,-1)
u=Block('黄','橙','棱',-1,0,1)
v=Block('面','橙','面',-1,0,0)
w=Block('白','橙','棱',-1,0,-1)
x=Block('黄','橙','蓝',-1,-1,1)
y=Block('棱','橙','蓝',-1,-1,0)
z=Block('白','橙','蓝',-1,-1,-1)
Ori=[a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z]

#实例化2：将当前状态存储于Bl列表
A=Block('黄','红','绿',1,1,1)
B=Block('棱','红','绿',1,1,0)
C=Block('白','红','绿',1,1,-1)
D=Block('黄','红','棱',1,0,1)
E=Block('面','红','面',1,0,0)
F=Block('白','红','棱',1,0,-1)
G=Block('黄','红','蓝',1,-1,1)
H=Block('棱','红','蓝',1,-1,0)
I=Block('白','红','蓝',1,-1,-1)
J=Block('黄','棱','绿',0,1,1)
K=Block('面','面','绿',0,1,0)
L=Block('白','棱','绿',0,1,-1)
M=Block('黄','面','面',0,0,1)
N=Block('白','面','面',0,0,-1)

O=Block('黄','棱','蓝',0,-1,1)
P=Block('面','面','蓝',0,-1,0)
Q=Block('白','棱','蓝',0,-1,-1)
R=Block('黄','橙','绿',-1,1,1)
S=Block('棱','橙','绿',-1,1,0)
T=Block('白','橙','绿',-1,1,-1)
U=Block('黄','橙','棱',-1,0,1)
V=Block('面','橙','面',-1,0,0)
W=Block('白','橙','棱',-1,0,-1)
X=Block('黄','橙','蓝',-1,-1,1)
Y=Block('棱','橙','蓝',-1,-1,0)
Z=Block('白','橙','蓝',-1,-1,-1)
Bl=[A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z]

#写出所有小块、每层小块的下标列表
AllBl=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25]
ThirdBl=[0,3,6,9,12,14,17,20,23]
SecondBl=[1,4,7,10,15,18,21,24]
FirstBl=[2,5,8,11,13,16,19,22,25]

#可视化的基本信息：颜色、坐标
color={'黄':(255,255,0),'白':(255,255,255),'红':(255,0,0),'橙':(255,128,0),
       '蓝':(0,0,255),'绿':(0,255,0),'棱':(0,0,0),'面':(0,0,0)}

cn={(1,1,1):[(250,100,48,48),(250,150,48,48),(300,150,48,48)],
    (1,1,0):[(0,0,0,0),(250,200,48,48),(300,200,48,48)],
    (1,1,-1):[(250,300,48,48),(250,250,48,48),(300,250,48,48)],
    (1,0,1):[(200,100,48,48),(200,150,48,48),(0,0,0,0),],
    (1,0,0):[(0,0,0,0),(200,200,48,48),(0,0,0,0)],
    (1,0,-1):[(200,300,48,48),(200,250,48,48),(0,0,0,0)],
    (1,-1,1):[(150,100,48,48),(150,150,48,48),(100,150,48,48)],    
    (1,-1,0):[(0,0,0,0),(150,200,48,48),(100,200,48,48)],
    (1,-1,-1):[(150,300,48,48),(150,250,48,48),(100,250,48,48)],
    (0,1,1):[(250,50,48,48),(0,0,0,0),(350,150,48,48)],
    (0,1,0):[(0,0,0,0),(0,0,0,0),(350,200,48,48)],
    (0,1,-1):[(250,350,48,48),(0,0,0,0),(350,250,48,48)],
    (0,0,1):[(200,50,48,48),(0,0,0,0),(0,0,0,0)],
    (0,0,-1):[(200,350,48,49),(0,0,0,0),(0,0,0,0)],
    (0,-1,1):[(150,50,48,48),(0,0,0,0),(50,150,48,48)],
    (0,-1,0):[(0,0,0,0),(0,0,0,0),(50,200,48,48)],
    (0,-1,-1):[(150,350,48,48),(0,0,0,0),(50,250,48,48)],
    (-1,1,1):[(250,0,48,48),(450,150,48,48),(400,150,48,48)],
    (-1,1,0):[(0,0,0,0),(450,200,48,48),(400,200,48,48)],
    (-1,1,-1):[(250,400,48,48),(450,250,48,48),(400,250,48,48)],
    (-1,0,1):[(200,0,48,48),(500,150,48,48),(0,0,0,0)],
    (-1,0,0):[(0,0,0,0),(500,200,48,48),(0,0,0,0)],
    (-1,0,-1):[(200,400,48,48),(500,250,48,48),(0,0,0,0)],
    (-1,-1,1):[(150,0,48,48),(550,150,48,48),(0,150,48,48)],
    (-1,-1,0):[(0,0,0,0),(550,200,48,48),(0,200,48,48)],
    (-1,-1,-1):[(150,400,48,48),(550,250,48,48),(0,250,48,48)]}

#定义绘出小块状态的函数（自带刷新和1s延时）
def display():
    for i in Bl:
        pygame.draw.rect(canvas,color[i.a],cn[i.cn][0])
        pygame.draw.rect(canvas,color[i.b],cn[i.cn][1])
        pygame.draw.rect(canvas,color[i.c],cn[i.cn][2])
    pygame.display.update()
    waitUntilClick()

#定义写出小块状态的函数
def exhibit():
    for i in Bl:
        print(i.color,'小块当前位置是',i.cn)

#横向：26个小块一起做：（共18个方法）
def r():
    for i in Bl:
        if i.ar[0][1]==1:
            i.Right()
        else:
            i.ar=i.ar
    display()

def rr():
    for i in Bl:
        if i.ar[0][1]==1:
            i.Left()
        else:
            i.ar=i.ar
    display()

def u():
    for i in Bl:
        if i.ar[0][2]==1:
            i.Up()
        else:
            i.ar=i.ar
    display()

def uu():
    for i in Bl:
        if i.ar[0][2]==1:
            i.Down()
        else:
            i.ar=i.ar
    display()

def f():
    for i in Bl:
        if i.ar[0][0]==1:
            i.Front()
        else:
            i.ar=i.ar
    display()


def ff():
    for i in Bl:
        if i.ar[0][0]==1:
            i.Behind()
        else:
            i.ar=i.ar
    display()


def l():
    for i in Bl:
        if i.ar[0][1]==-1:
            i.Left()
        else:
            i.ar=i.ar
    display()


def ll():
    for i in Bl:
        if i.ar[0][1]==-1:
            i.Right()
        else:
            i.ar=i.ar
    display()


def d():
    for i in Bl:
        if i.ar[0][2]==-1:
            i.Down()
        else:
            i.ar=i.ar
    display()


def dd():
    for i in Bl:
        if i.ar[0][2]==-1:
            i.Up()
        else:
            i.ar=i.ar
    display()


def b():
    for i in Bl:
        if i.ar[0][0]==-1:
            i.Behind()
        else:
            i.ar=i.ar
    display()


def bb():
    for i in Bl:
        if i.ar[0][0]==-1:
            i.Front()
        else:
            i.ar=i.ar
    display()


def x():
    for i in Bl:
        if i.ar[0][0]==0:
            i.Front()
        else:
            i.ar=i.ar
    display()


def xx():
    for i in Bl:
        if i.ar[0][0]==0:
            i.Behind()
        else:
            i.ar=i.ar
    display()


def y():
    for i in Bl:
        if i.ar[0][1]==0:
            i.Right()
        else:
            i.ar=i.ar
    display()


def yy():
    for i in Bl:
        if i.ar[0][1]==0:
            i.Left()
        else:
            i.ar=i.ar
    display()


def z():
    for i in Bl:
        if i.ar[0][2]==0:
            i.Up()
        else:
            i.ar=i.ar
    display()


def zz():
    for i in Bl:
        if i.ar[0][2]==0:
            i.Down()
        else:
            i.ar=i.ar
    display()


#纵向：存储必要的魔方公式（采用音序命名）:
#上左下右
def szxy():
    r()
    u()
    rr()
    uu()
#【左】上右下左
def syxz():
    ll()
    uu()
    l()
    u()
#小鱼
def xysyxyys():
    rr()
    uu()
    r()
    uu()
    rr()
    uu()
    uu()
    r()
#【左】小鱼
def xzszxzzs():
    l()
    u()
    ll()
    u()
    l()
    u()
    u()
    ll()
#眼睛
def szxtszxyxyssyxy():
    r()
    u()
    rr()
    ff()
    szxy()
    rr()
    f()
    r()
    r()
    uu()
    rr()
    uu()
#三棱顺轮换
def sszszxyxyxzx():
    r()
    r()
    u()
    szxy()
    rr()
    uu()
    rr()
    u()
    rr()
#三棱逆轮换
def syszszsyxyss():
    r()
    uu()
    r()
    u()
    r()
    u()
    r()
    uu()
    rr()
    uu()
    r()
    r()
#【左】四棱对轮换
def xszxszzxszxs():
    y()
    y()
    u()
    y()
    y()
    u()
    u()
    y()
    y()
    u()
    y()
    y()
#【左】四棱邻轮换
def szsszsszszzssy():
    y()
    u()
    y()
    y()
    u()
    y()
    y()
    u()
    y()
    u()
    u()
    y()
    y()
    uu()

#公式打包
#将第七步用到的所有魔方公式存储在同一个列表中
Formula6_str=["szxtszxyxyssyxy"]
Formula6=[]
Formula7_str=["syszszsyxyss","sszszxyxyxzx","xszxszzxszxs","szsszsszszzssy"]
Formula7=[]
#定义公示名称“去皮”方法
def peel(set1,set2):
    for i in set1:
        set2.append(eval(i))

peel(Formula6_str,Formula6)
peel(Formula7_str,Formula7)

#定义判断指定列表中的小块的当前状态与还原状态是否一致的数学方法
def judge(set):
    List=[]
    for i in set:
        if Bl[i].cn!=Ori[i].cn or Bl[i].color!=Ori[i].color:
            List.append(False)
    for i in List:
        if i==False:
            return False

#定义判断指定列表中的小块的当前坐标与还原坐标是否一致的数学方法
def judgeCn(set):
    List=[]
    for i in set:
        if Bl[i].cn!=Ori[i].cn:
            List.append(False)
    for i in List:
        if i==False:
            return False

#定义判断指定列表中的小块的当前朝向与还原朝向是否一致的数学方法
def judgeColor(set,subscript):
    List=[]
    for i in set:
        for j in subscript:
            if Bl[i].color[j]!=Ori[i].color[j]:
                List.append(False)
    for i in List:
        if i==False:
            return False

#对循环操作的判断
def judgeSzxy():
    times=1
    szxy()
    while judge(AllBl)==False:
        szxy()
        times+=1
    print('经过了',times,'次“上左下右”旋转，魔方复原')

def judgeXysyxyys():
    times=1
    xysyxyys()
    while judge(AllBl)==False:
        xysyxyys()
        times +=1
    print('经过了',times,'次“右手小鱼”旋转，魔方复原')

#实现第七步的自动还原
List7=[]
def judge7():
    if judge(FirstBl and SecondBl)==None and judgeColor(ThirdBl,[0])==None:
        for i in [[0,3,6],[0,9,17],[6,14,23],[17,20,23]]:
            if Bl[i[1]].cn[0]==Bl[i[0]].cn[0]==Bl[i[2]].cn[0] or Bl[i[1]].cn[1]==Bl[i[0]].cn[1]==Bl[i[2]].cn[1]:
                List7.append(i[1])
        if len(List7)==4:
            judge70()
        elif len(List7)==0:
            judge71()
        else:
            judge72()
#第七步的情况1：四棱都已还原
def judge70():
    while Bl[3].cn[0]!=1:
        u()

#第七步的情况2：四棱都未还原
def judge71():
    while Bl[3].cn[0]==0:
        u()

    if Bl[3].cn[0]==Bl[17].cn[0]:
        interact(Formula7_str[2])
        Formula7[2]()

    else:
        if Bl[3].cn[0]*Bl[0].cn[1]==-1:
            interact(Formula7_str[3])
            Formula7[3]()

        else:
            u()
            interact(Formula7_str[3])
            Formula7[3]()

    while Bl[3].cn[0]!=1:
        u()

#第七步的情况3：恰有一棱已还原
def judge72():
    while Bl[List7[0]].cn[0]!=-1:
        u()

    if List7[0]==3:
        temp=20
    elif List7[0]==20:
        temp=3
    elif List7[0]==9:
        temp=14
    else:
        temp=9
    if Bl[temp].cn[1]==-1:
        interact(Formula7_str[0])
        Formula7[0]()

    else:
        interact(Formula7_str[1])
        Formula7[1]()

    while Bl[3].cn[0]!=1:
        u()

#定义交互方法
def interact(formula):
    a=input('input next formula:')
    if a==formula:
        print("Brilliant! Let's do it together!")
    else:
        print('Wrong formula.')
        b=input('Please input again:')
        if b==formula:
            print("Wonderful!Let's do it together!")
        else:
            print('Wrong formula.Please follow me:',formula)

            
            
#根据指令打乱（生成初状态）
disorders=[sszszxyxyxzx]
def disorder():
    for i in disorders:
        i()

#展台
display()
disorder()
waitUntilClick()
pygame.display.update()
judge7()
display()
waitUntilClose()
