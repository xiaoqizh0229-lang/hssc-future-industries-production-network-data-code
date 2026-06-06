# -*- coding: utf-8 -*-
"""
Created on Mon Mar 31 15:28:21 2025

@author: anonymized for peer review
"""

from numpy import *
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os
import json
from functools import reduce
a=os.listdir(r'.')
provs=['安徽','北京','重庆','福建','甘肃','广东','广西','贵州','海南','河北','河南','黑龙江','湖北','湖南','吉林','江苏','江西','辽宁','内蒙古','宁夏','青海','山东','山西','陕西','上海','四川','天津','西藏','新疆','云南','浙江']
indus=['1. 未来制造','2. 未来信息','3. 未来材料','4. 未来能源','5. 未来空间','6. 未来健康']
path2=r'./data/metadata'
path='.'
sn=pd.read_excel(path2+r'\Sector_name.xlsx',sheet_name='Sheet2')

sn=sn.fillna('')
#provs=(sn['行业']+sn['future']).to_list()
name='provs'
out=[]
t=.08
for it in provs:
        if '未来' not in it:
            print(it)
            it=it.replace(' ' ,'')
        with open(str(t)+it+'_multi_G_stats_with_weight.json','r', encoding='utf-8') as json_file:
            data = json.load(json_file)
        o=[]
        for item in indus:
            o+=[it,data[it+','+item][5]]
        out.append(o)
ss=lambda a,b:a+b
out=pd.DataFrame(out,columns=reduce(ss,[[it,'up'] for it in indus]))
o=pd.DataFrame([])
for i in range(6):
    o1=out.iloc[:,[2*i,2*i+1]].sort_values('up',ascending=False)
    o1.index=arange(len(o1))
    print(o1)
    o=pd.concat([o,o1],axis=1)
    print(o)

o.to_excel(str(t)+'ranking_'+name+'1.xlsx',index=False)
'''
out=[]
for it in provs:
        if '未来' not in it:
            print(it)
            it=it.replace(' ' ,'')
        with open(it+'_multi_G_stats_with_weight.json','r', encoding='utf-8') as json_file:
            data = json.load(json_file)
        o=[]
        for item in indus:
            o+=[it,data[it+','+item][7],it,data[it+','+item][8]]
        out.append(o)
out=pd.DataFrame(out,columns=reduce(ss,[[it,'up',it,'down'] for it in indus]))
out.to_excel(str(t)+'ranking1_'+name+'1.xlsx',index=False)'''
        