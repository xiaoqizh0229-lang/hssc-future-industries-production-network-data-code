# -*- coding: utf-8 -*-
"""
Created on Mon Mar 24 13:18:39 2025

@author: anonymized for peer review
"""

#为了实现节点分类，并为每类节点设置不同的颜色和标记样式（marker），我们可以在现有代码的基础上进行扩展。以下是更新后的代码，支持节点分类以及自定义的marker和颜色。


import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
plt.rcParams['font.family'] = 'SimHei'  # 设置黑体（适合中文）
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号
import numpy as np
top=100
def visualize_directed_network(edges_by_class, node_classes, labeled_nodes, ax,mascale,node_size=30, font_size=5.5):
    """
    可视化一个有向网络。
    
    参数:
        edges_by_class (dict): 按类别划分的边，格式为 {class_name: [(node1, node2, weight), ...]}。
        node_classes (dict): 节点分类，格式为 {class_name: [node_list]}。
        labeled_nodes (list): 需要标注名称的节点列表。
        node_size (int): 节点大小，默认为300。
        font_size (int): 节点标签字体大小，默认为10。
    """
    # 创建一个有向图
    G = nx.DiGraph()

    # 添加所有边到图中
    for edge in edges_by_class['Within-Core Edges']:
        u, v, weight = edge
        G.add_edge(u, v, weight=weight, class_name='Core')
    np.random.seed(10)
    pos = nx.spring_layout(G)
    
    pos1=array([item for item in pos.values()])
    print(pos,pos1)
    hmax,hmin=max(pos1[:,0]),min(pos1[:,0])
    vmax,vmin=max(pos1[:,1]),min(pos1[:,1])
    for class_name, edges in edges_by_class.items():
        if class_name!='Within-Core Edges':
            for edge in edges:
                u, v, weight = edge
                G.add_edge(u, v, weight=weight, class_name=class_name)
    for i, (class_name, nodes) in enumerate(node_classes.items()):
        
        
        
        if class_name=='up':
            for j,node in enumerate(nodes):
                pos[node]=array([hmin-1,vmax+(vmax-vmin)/2-2*(vmax-vmin)*j/len(nodes)])
        if class_name=='down':
            for j,node in enumerate(nodes):
                pos[node]=array([hmax+1,vmax+(vmax-vmin)/2-2*(vmax-vmin)*j/len(nodes)])
        if class_name=='Up':
            for j,node in enumerate(nodes):
                if node not in pos.keys():
                    pos[node]=array([hmin-2,vmax+(vmax-vmin)-3*(vmax-vmin)*j/len(nodes)])
        if class_name=='Down':
            for j,node in enumerate(nodes):
                if node not in pos.keys():
                    pos[node]=array([hmax+2,vmax+(vmax-vmin)-3*(vmax-vmin)*j/len(nodes)])
        
        #if class_name=='Type6':
        #    for j,node in enumerate(nodes):
        #        pos[node]=array([hmax+2,vmax+(vmax-vmin)/2-2*(vmax-vmin)*j/len(nodes)])
    # 设置布局
    

    # 定义节点颜色和marker样式
    color_palette = ['r','g','b','k']#plt.cm.get_cmap('tab10')  # 使用tab10颜色映射
    marker_styles = ['o', 's', '^', 'v', 'D', 'p', '*', 'h', '+', 'x']  # 不同的marker样式

    ns={'core':15,'up':15,'down':15,'Up':10,'Down':10}
    # 绘制节点
    drawn=[]
    for i, (class_name, nodes) in enumerate(node_classes.items()):
        print(i,class_name,nodes)
        to_draw=[node for node in nodes if node not in drawn]
        nx.draw_networkx_nodes(
            G,
            pos,ax=ax,
            nodelist=to_draw,
            node_size=ns[class_name],
            node_color=[color_palette[i % 4]]*len(to_draw),  # 不同类别的颜色
            node_shape=marker_styles[i % len(marker_styles)],  # 不同的marker样式
            label=class_name
        )
        drawn=drawn+to_draw
    

    # 根据类别绘制边
    for i, (class_name, edges) in enumerate(edges_by_class.items()):
        edge_list = [(u, v) for u, v, _ in edges]
        weights = [d['weight'] for u, v, d in G.edges(data=True) if (u, v) in edge_list]
        print(i,class_name,len(weights))
        # 连边粗细与透明度根据权重调整
        widths = [abs(w/mscale) * 2 for w in weights]  # 调整宽度比例
        alphas = [abs(w) / mscale for w in weights]  # 调整透明度

        # 绘制边
        nx.draw_networkx_edges(
            G,
            pos,
            ax=ax,
            edgelist=edge_list,
            edge_color=[color_palette[i % 4]]*len(edge_list),  # 不同类别的颜色
            arrows=True,
            arrowstyle="->",
            width=widths,
            alpha=alphas,
            connectionstyle="arc3,rad=0.1" # 箭头稍微弯曲以区分
            #edge_label=class_name
        )

     # ========= 关键改动：只标注入度 top3 和出度 top3 的节点 =========
    # 使用“加权”入度和出度（以边的 weight 为权重）
    in_deg_dict = dict(G.in_degree(weight='weight'))
    out_deg_dict = dict(G.out_degree(weight='weight'))

    # 取入度 top3
    in_top3 = sorted(in_deg_dict.items(), key=lambda x: x[1], reverse=True)[:3]
    # 取出度 top3
    out_top3 = sorted(out_deg_dict.items(), key=lambda x: x[1], reverse=True)[:3]

    in_nodes = {n for n, _ in in_top3}
    out_nodes = {n for n, _ in out_top3}

    print("Top3 in-degree nodes:", in_top3)
    print("Top3 out-degree nodes:", out_top3)

    # ========= 三类节点：入度 top3 / 出度 top3 / 同时 top3 =========
    both_nodes = in_nodes & out_nodes      # 入度&出度 top3
    only_in = in_nodes - both_nodes        # 仅入度 top3
    only_out = out_nodes - both_nodes      # 仅出度 top3

    # ============= 使用旋转角度区分标签 ============= #
    # 1) 既是入度 Top3 又是出度 Top3：不旋转
    
    for node in both_nodes:
        ax.text(
            pos[node][0]+0.09,
            pos[node][1],
            node.split('、')[0][:6],
            fontsize=font_size,
            fontfamily='SimHei',
            color='black',
            rotation=0,
            rotation_mode='anchor',
            horizontalalignment='center',
            verticalalignment='center'
        )

    # 2) 仅入度 Top3：文字旋转 -45°
    for node in only_in:
        ax.text(
            pos[node][0]-.05,
            pos[node][1]+.07,
            node.split('、')[0][:6],
            fontsize=font_size,
            fontfamily='SimHei',
            color='black',
            rotation=-25,
            rotation_mode='anchor',
            horizontalalignment='center',
            verticalalignment='center'
        )

    # 3) 仅出度 Top3：文字旋转 +45°
    for node in only_out:
        ax.text(
            pos[node][0]-.05,
            pos[node][1]+.07,
            node.split('、')[0][:6],
            fontsize=font_size,
            fontfamily='SimHei',
            color='black',
            rotation=25,
            rotation_mode='anchor',
            horizontalalignment='center',
            verticalalignment='center'
        )
    # 要标注名字的节点集合
    '''
    labeled_set = {n for n, _ in in_top3} | {n for n, _ in out_top3}
    print("Top3 in-degree nodes:", in_top3)
    print("Top3 out-degree nodes:", out_top3)
    print("Nodes to label:", labeled_set)

    # 只给这些节点加文字标签
    labels = {
        node: node.split(' ')[0] if node in labeled_set else ''
        for node in G.nodes()
    }
    #labels = {node: node if node in labeled_nodes else '' for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, ax=ax,labels=labels, font_size=font_size,font_family='SimHei', font_color='black')'''
    #ax.legend(loc='lower center',ncols=5)
    # 显示图形
    plt.axis('off')
    

def insert_inorder(a,b):
    c=[]
    for item in a:
        if item not in b and item not in c:
            c.append(item)
            
    return c
# 示例用法
if __name__ == "__main__":
    import json
    from numpy import *
    from functools import reduce
    # Opening JSON file
    t=.1
    prov='浙江'
    with open(str(t)+prov+'_multi_G_stats_with_weight.json','r', encoding='utf-8') as json_file:
        data = json.load(json_file)
    label={item:i for i,item in enumerate(data['label'])}
    
    indus=[]
    ms={'1. 未来制造':1.2,'2. 未来信息':1.2,'3. 未来材料':2,'4. 未来能源':2,'5. 未来空间':1.3,'6. 未来健康':1.2}
    for item in data.keys():
        if 'weight' in item:
            indus.append(item.split(' ')[0]+' '+item.split(' ')[1])
            weights=array(data[item]).T
            
            n=weights.flatten()
            n.sort()
            
            sTheta= n[argmax(n/n[-1]>t)]
            Theta=sTheta**2
            
            clas=array([weights[:,0]>sTheta,weights[:,1]>sTheta],dtype=int).T
            #clas=array(data[item.split(' ')[0]+' '+item.split(' ')[1]+' net']).T
            print(sum(clas[:,0].astype(bool) & clas[:,1].astype(bool)))
            core=array(data['label'])[clas[:,0].astype(bool) & clas[:,1].astype(bool)].tolist()
            eclass1=[]
            for it in core:
                for it1 in core:
                    if it!=it1:
                        #print(1,it,it1)
                        eclass1.append((it,it1,weights[label[it],0]*weights[label[it1],1]))
            
            mat=outer(weights[:,0],weights[:,1])
            mat=mat*(mat>=Theta)
            
            mat1=outer(weights[:,0]*clas[:,0],weights[:,1]*clas[:,1])
            
            mat2=mat1-outer(weights[:,0]*clas[:,0]*clas[:,1],weights[:,1]*clas[:,0]*clas[:,1])
            mat3=mat2.flatten()
            mat3.sort()
            top100=mat3[-top]
            
            wmat1=where(mat2>=top100)
            eclass2=[]
            ns2=[]
            nl=[]
            for i in range(top):
                it,it1=data['label'][wmat1[0][i]],data['label'][wmat1[1][i]]
                #print(2,it,it1)
                val=(it,it1,mat2[wmat1[0][i],wmat1[1][i]])
                #rint(data['label'][wmat1[0][i]] in core and data['label'][wmat1[1][i]] in core)
                if val not in eclass1:
                    eclass2.append(val)
            es2=pd.DataFrame(eclass2,columns=['start','end','val'])
            es2.sort_values('val',inplace=True,ascending=False)
            es2=array(es2)
            ns2=[es2[:,0].tolist(),es2[:,1].tolist()]
            
            #mat[np.ix_(where(clas[:,0]!=0)[0],where(clas[:,1]!=0)[0])]=0
            mat4=mat.copy()-mat1.copy()
            
            mat4[arange(mat4.shape[0]),arange(mat4.shape[0])]=0
            mat5=mat4.flatten()
            mat5.sort()
            top100=mat5[-top]
            print('top100',top100,sum(mat4<0),sum(absolute(mat4[clas[:,0].astype(bool),:][:,clas[:,1].astype(bool)])))
            wmat2=where(mat4>=top100)
            eclass3=[]
            ns3=[]
            nl=[]
            for i in range(top):
                it,it1=data['label'][wmat2[0][i]],data['label'][wmat2[1][i]]
                val=(it,it1,mat4[wmat2[0][i],wmat2[1][i]])
                print(3,val)
                #if (it in ns2[0] and it1 in core):
                #    print(it,it1)
                if val not in eclass1 and val not in eclass2 and not (it in ns2[0] and it1 in core):
                    
                    eclass3.append(val)
            es3=pd.DataFrame(eclass3,columns=['start','end','val'])
            es3.sort_values('val',inplace=True,ascending=False)
            es3=array(es3)
            ns3=[es3[:,0].tolist(),es3[:,1].tolist()]
            print(ns3[0],core,ns2[0])
            edges_by_class = {
                "Within-Core Edges": eclass1,
                "Hub Edges": eclass2, 
                "Rag Edges": eclass3
            }

            # 定义节点分类
            #print(type(wmat1[0]))
            ls1=list(set(ns2[0]))
            ls2=list(set(ns2[1]))
            ls3=list(set(ns3[0]))
            ls4=list(set(ns3[1]))
            node_classes = {
                "core": core,
                "up": insert_inorder(ns2[0],core),#[it for it in ls1 if it not in core],
                "down": insert_inorder(ns2[1],core),#[it for it in ls2 if it not in core],
                "Up": insert_inorder(ns3[0],ns2[0]+core),#[it for it in ls3 if it not in ls1+core],
                "Down": insert_inorder(ns3[1],ns2[1]+core)#[it for it in ls4 if it not in ls2+core]
                #"Type6": [it for it in data[item.split(' ')[0]+' '+item.split(' ')[1]+' original'] if it not in core+ls1+ls2+ls3+ls4]
            }
            
            with open(item.split(' ')[0]+' '+item.split(' ')[1]+"_key_nodes.json", "w",encoding='utf-8') as outfile: 
                json.dump(node_classes , outfile,ensure_ascii=False)
            # 定义需要标注的节点
            #print(node_classes['Type2'],node_classes['Type5'])#,ls3)
            ss=lambda a,b:a+b    
            labeled_nodes = reduce(ss,[v for v in node_classes.values()])
            fig= plt.figure(item.split(' ')[0]+' '+item.split(' ')[1])
            ax=fig.add_subplot([0.05,0.05,0.9,0.9])
            #ax.set_title(item.split(' ')[0]+' '+item.split(' ')[1])
            mat[arange(mat.shape[0]),arange(mat.shape[0])]=0
            if item not in ms.keys():
                a=2
            else:
                a=ms[item]
            mscale=amax(mat)*a
            visualize_directed_network(edges_by_class, node_classes, labeled_nodes,ax,mscale)

    plt.show()    

'''功能说明：

节点分类：

node_classes参数接受一个字典，键是节点类别名称，值是属于该类别的节点列表。
每个类别的节点使用不同的颜色和标记样式（marker）进行区分。

颜色和标记样式：

使用color_palette为节点分配颜色。
使用marker_styles列表为节点分配不同的标记样式（如圆圈o、正方形s、三角形^等）。

连边分类：

边的类别仍然通过edges_by_class参数指定，不同类别的边具有不同的颜色。

节点名称标注：

用户可以通过labeled_nodes参数指定哪些节点需要标注名称。
示例效果：

运行上述代码后，您将看到一个有向网络图，其中：

不同类别的节点具有不同的颜色和标记样式（例如圆形、方形、三角形等）。
不同类别的边具有不同的颜色。
边的粗细和透明度反映了权重的大小。
指定的节点（如"A", “C”, “E”）被标注了名称。

如果有其他需求或需要进一步调整，请随时告知！'''



