# -*- coding: utf-8 -*-
"""
Created on Thu Mar 13 15:25:55 2025

@author: anonymized for peer review
"""
import scipy.io as sio
import pandas as pd 
from numpy import *
import mat73



path=r'./data/raw'
path1=r'./data/raw'
path2=r'./data/metadata'
'''
mat_data = mat73.loadmat(path+r'\340 MRIO_2017_Non.mat')
#mat_data = sio.loadmat(path+r'\China city MRIO_2017.mat')
print(array(mat_data['Meta']['City_Name']))#.keys())
dfIO= array(mat_data['MRIO']['Z'])
dfFinal=array(mat_data['MRIO']['F'])
dfVA=array(mat_data['MRIO']['VA'])
'''
'''
cn=pd.DataFrame(mat_data['Meta']['City_Name'])
cn.to_excel(path2+r'\City_name.xlsx',index=False)
sn=pd.DataFrame(mat_data['Meta']['Sector_Name'])
sn.to_excel(path2+r'\Sector_name.xlsx',index=False)
'''

'''
cn=pd.read_excel(path2+r'\Guizhou_Marked_Cities.xlsx')
sn=pd.read_excel(path2+r'\Sector_name.xlsx')
sn.fillna('',inplace=True)
cat=[]
for i in cn.index:
    for j in sn.index:
        item=cn.loc[i,'城市']
        it=sn.loc[j,'行业']+sn.loc[j,'future']
        if cn.loc[i,'Guizhou_Flag']=='Yes':
            item+=' 贵州'
        cat.append(item+' '+it)


total=dot(ones(dfIO.shape[0]),dfIO)+dot(ones(dfVA.shape[0]),dfVA)[:dfIO.shape[1]]
print(where(total==0),array(cat)[where(total==0)[0]])
dfIO=dfIO/total
dfIO[:,total==0]=0
dfIO=pd.DataFrame(dfIO,columns=cat)

dfIO['in/out']=cat
dfIO=dfIO[['in/out']+cat]
dfIO.to_csv(path+r'\IO.xlsx',encoding='utf-8',index=False)
'''
data=pd.read_csv(path+r'\IO.xlsx',encoding='utf-8')
da=array(data)[42:,43:].astype(float)
print(da)

lda=linalg.inv(diag(ones(da.shape[0]))-da)
print(lda)
cols=data.columns.values.tolist()[43:]
print(cols)
lda=pd.DataFrame(lda,columns=cols)
lda['in/out']=cols#data['in/out']
lda=lda[['in/out']+cols]
lda.to_csv(path+r'\Liontief_IO.csv',index=False,encoding='utf-8')

data=pd.read_csv(path+r'\Liontief_IO.csv',encoding='utf-8')
cols=array(data['in/out'])
print(cols)
all_list=[]
for i in range(6):
    all_list.append(where(array([str(i+1)+'.未来' in item for item in cols]))[0])
all_list.append(where(array(['贵州' in item for item in cols]))[0])
data=array(data)[:,1:].astype(float)
knowledge=[]
from functools import reduce
ss=lambda x,y:x+y
for item in all_list:
    knowledge.append(dot(ones(len(item))/len(item),data[item]))
    knowledge.append(dot(data[:,item],ones(len(item))/len(item)))
out=pd.DataFrame(array(knowledge).T,columns=reduce(ss,[[str(i+1)+'.未来 out',str(i+1)+'.未来 in'] for i in range(6)])+['贵州 out','贵州 in'])
out.index=cols
out.to_csv(path+r'\knowledge.csv',encoding='utf-8')
    