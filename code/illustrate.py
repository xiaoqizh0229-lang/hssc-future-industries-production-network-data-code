# -*- coding: utf-8 -*-
"""
Created on Thu May  8 14:02:41 2025

@author: anonymized for peer review
"""

from numpy import *
import matplotlib.pyplot as plt

a=zeros((100,100))
a[ix_(arange(20,40),arange(20,40))]=2
a[ix_(arange(20),arange(20,65))]=1
a[ix_(arange(20,40),arange(40,65))]=1
b=arange(40)
c=append(arange(20),arange(65,100))
d=arange(40,100)
e=arange(20,65)
B,C=meshgrid(b,c)
D,E=meshgrid(d,e)
print(D.shape,E)
print(B.shape,C)
rand1=array([random.randint(low=0,high=40,size=100),random.randint(low=0,high=55,size=100)]).T
rand2=array([random.randint(low=0,high=60,size=200),random.randint(low=0,high=45,size=200)]).T
for i in range(rand1.shape[0]):
    it=rand1[i]
    print(it)
    a[B.T[it[0],it[1]],C.T[it[0],it[1]]]=0.5
for i in range(rand2.shape[0]):
    it=rand2[i]
    #print(it,D.T[it],E.T[it])
    a[D.T[it[0],it[1]],E.T[it[0],it[1]]]=0.5  
print(a)
fig=plt.figure('a')
ax=fig.add_subplot(111)
ax.imshow(a, cmap='BuPu')  # 'gray'表示灰度映射
ax.set_xticks([])#axis('off')
ax.set_yticks([])
fig.savefig('illustration.png',dpi=300)
plt.show()
