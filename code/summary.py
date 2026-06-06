# -*- coding: utf-8 -*-
"""
Created on Wed Aug  6 09:39:14 2025

@author: anonymized for peer review
"""

import pandas as pd
from numpy import *
xwl=pd.ExcelWriter('summary.xlsx')
year=['2010','2015','201701','201801','202001']#
for y in year:
    data=pd.read_excel(y+'.xlsx')
    print(y,data)
    if y in year[:1]:
        num=41
    else:
        num=42
    table=array(data.iloc[:num,1:1+num],dtype=float)
    table/=array(data.iloc[-1,1:1+num],dtype=float)
    table=linalg.inv(diag(ones(num))-table)
    #table2=data.iloc[1+42:1+42+42,3:3+42]
    indus=data.columns.values.tolist()[1:1+num]
    print(indus)
    vad=array(data.iloc[-2,1:1+num],dtype=float)
    out=[vad,dot(table,ones(num)),dot(ones(num),table)]
    out=pd.DataFrame(array(out,dtype=float).T,columns=['Value added','upstream','downstream'])
    out['industry']=indus
    out.sort_values(['Value added','upstream','downstream'],ascending=False,inplace=True)
    out[['industry','Value added','upstream','downstream']].to_excel(xwl,sheet_name=y,index=False)
xwl._save()
    