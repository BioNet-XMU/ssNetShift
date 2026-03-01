#
import pandas as pd
import xml.etree.ElementTree as ET
#
# f = open("E:\BIONET\PathBank\pathbank_all_reactions/all_pathway_reactions/rattus_norvegicus_reactions.rxn",encoding='utf-8')
# # f = open("E:\BIONET\PathBank/2/22-rdf-syntax-ns.rdf",encoding='utf-8')
# date = f.read().splitlines()
#
#
# m = []
# for i in range(len(date)):
#     if date[i] == '$RXN':
#         # print(date[i])
#         m.append(i)
# print(m)
#
# n = []
# for i in range(len(date)-4):
#     if date[i] == '$RXN':
#         rp = date[i+4]
#         r = rp[2]
#         p = rp[5]
#         n.append((int(r),int(p)))
#
#
#
# R = []
# for mm in range(len(m)-1):
#
#     w = date[m[mm]:m[mm+1]]
#     reaction = []
#
#     for x in range(len(w)-2):
#         if w[x] == '$MOL':
#             reaction.append(w[x+2].strip())
#     R.append(reaction)
#
# w = date[m[mm+1]:]
# reaction = []
#
# for x in range(len(w)-2):
#     if w[x] == '$MOL':
#         reaction.append(w[x+2].strip())
# R.append(reaction)
#
# print(n)
#
# Mpd = pd.DataFrame()
# Rlist = []
# Plist = []
# for i in range(len(n)):
#     rNum = n[i][0]
#     pNum = n[i][1]
#
#     rlist = R[i]
#
#     r = rlist[0:rNum]
#     p = rlist[rNum:]
#
#     for rr in r:
#         for pp in p:
#             Rlist.append(rr)
#             Plist.append(pp)
# Mpd['reactant'] = Rlist
# Mpd['product'] = Plist
#
# Mpd.to_excel('E:\BIONET\PathBank/res/rattus_norvegicus_reactions_mrvid.xlsx')
#


# pwml parsing

from xml.dom.minidom import parse

'''
from xml.dom.minidom import parse
#
f = open("E:\BIONET\PathBank\pwml/PW000002.pwml",encoding='utf-8')
# f = open("E:\BIONET\PathBank/2/22-rdf-syntax-ns.rdf",encoding='utf-8')
date = f.read().splitlines()
with open('E:\BIONET\PathBank/res/test3.xml','w',encoding='utf-8') as file:


    for i in date:

        # if i.strip().find('option') == True:
        if i.strip()[1:7] != 'option':


            file.write(i+'\n')  #写入第一行的文字(\n代表换行)

'''


def getpd(name,root):
    celltype = []
    celltypepd_col = []


    if name == 'pathway':
        for i in root.iter():
            if i.tag == 'super-pathway-visualization':
                celltypepd_col = [f.tag for f in i.iter() if f.tag!= 'pathway'][0:7]
                celltype = [f.text for f in i.iter() if f.tag!= 'pathway'][0:7]
        celltypepd = pd.DataFrame(celltype)
        celltypepd.index = celltypepd_col


    elif name == 'compound':
        for i in root.iter():
            if i.tag == 'super-pathway-visualization':

                for j in i.iter():

                    if j.tag == 'compound':
                        compoundpd_col  = [q.tag for q in j.iter()  ][0:29]
                        bb = [q.text for q in j.iter()  ][0:29]
                        celltype.append(bb)
                        celltypepd_col = compoundpd_col
                    celltypepd = pd.DataFrame(celltype)
                    celltypepd.columns = celltypepd_col

    elif name == 'reaction-left':

        for i in root.iter():

            if i.tag == 'reaction':
                a = [f.tag for f in i.iter() ][0:5]
                aval = [f.text for f in i.iter() ][0:5]

                for j in i.iter():
                    # print(j.tag,',',j.text)

                    if j.tag == 'reaction-left-element':
                        ltag = []
                        ltext = []
                        for jj in j.iter():
                            # if jj.tag!= 'reaction-left-element':
                            # print(j.text)
                            ltag.append(jj.tag)
                            ltext.append(jj.text)
                        celltype.append(aval+ltext)
                        celltypepd_col = a + ltag
                celltypepd = pd.DataFrame(celltype)

                celltypepd.columns = celltypepd_col

    elif name == 'reaction-right':
        # 右边
        for i in root.iter():

            if i.tag == 'reaction':
                a = [f.tag for f in i.iter()  ][0:5]
                aval = [f.text for f in i.iter()  ][0:5]

                Tag = []
                Text = []
                colist = []

                LeftTag = []
                RightTag = []

                LeftText = []
                RightText = []
                # 左边
                for j in i.iter():
                    # print(j.tag,',',j.text)

                    if j.tag == 'reaction-right-element':
                        ltag = []
                        ltext = []
                        for jj in j.iter():
                            # if jj.tag != 'reaction-right-element':
                            # print(j.text)
                            ltag.append(jj.tag)
                            ltext.append(jj.text)
                        celltype.append(aval + ltext)
                        celltypepd_col = a + ltag
                celltypepd = pd.DataFrame(celltype)

                celltypepd.columns = celltypepd_col

    else:

        for i in root.iter():
            if i.tag == 'super-pathway-visualization':
                a = [f.tag for f in i.iter()][0:7]
                for j in i.iter():
                    if j.tag == name:
                        celltag = []
                        celltext = []
                        for jj in j.iter():
                            # if jj.tag != name:
                            celltag.append(jj.tag)
                            celltext.append(jj.text)
                        celltype.append(celltext)
                        celltypepd_col = celltag
                celltypepd = pd.DataFrame(celltype)

                celltypepd.columns = celltypepd_col

    return celltypepd














import xml
import xml.etree.ElementTree as ET
from xml.dom.minidom import parse

filepath = 'E:\BIONET\PathBank/res/test3.xml'


tree = ET.parse(filepath)
root = tree.getroot()

rootlist = [(i.tag) for i in root]

s = []
for i in root.iter():
    if i.tag == 'pathway-visualization-contexts':
        for j in i.iter():
            if len(str(j.text).strip()) == 0:
                s.append(j.tag)
#
s = list(set(s))


# gpd = getpd('compound',root)
# print(gpd)




with pd.ExcelWriter('F:\OrganNet\Results\解析结果/pw000001.xlsx') as writer:
    k = ['pathway','cell-type','species','subcellular-location','tissue','biological-state','compound','element-state','reaction-enzyme','reaction-right','reaction-left']


    for kk in k:
        print(kk)
        gpd = getpd(kk,root)
        gpd.to_excel(writer, sheet_name=kk)
        print(gpd)


































    # for i in root.iter():

    #     if i.tag == 'reaction':
    #         a = [f.tag for f in i.iter()][0:5]
    #         aval = [f.text for f in i.iter()][0:5]
    #
    #         Tag = []
    #         Text = []
    #         colist = []
    #
    #
    #         LeftTag = []
    #         RightTag = []
    #
    #         LeftText = []
    #         RightText = []
    #         # 左边
    #         for j in i.iter():
    #             # print(j.tag,',',j.text)
    #
    #             if j.tag == 'reaction-left-element':
    #                 ltag = []
    #                 ltext = []
    #                 for jj in j.iter():
    #
    #                     # print(j.text)
    #                     ltag.append(jj.tag)
    #                     ltext.append(jj.text)
    #                 LeftText.append(aval+ltext)
    #                 rl.append(aval+ltext)
    #         rlpd = pd.DataFrame(rl)
    #         rlpd.columns = a + ltag
    #         # 右边
    #         for jr in i.iter():
    #             # print(j.tag,',',j.text)
    #
    #             if jr.tag == 'reaction-right-element':
    #                 rtag = []
    #                 rtext = []
    #                 for jjr in jr.iter():
    #
    #                     # print(j.text)
    #                     rtag.append(jjr.tag)
    #                     rtext.append(jjr.text)
    #                 RightText.append(aval+rtext)
    #                 rr.append(aval+rtext)
    #
    #         rrpd = pd.DataFrame(rr)
    #         rrpd.columns = a+rtag
    #
    # print(rlpd)
    # print(rrpd)
    # rlpd.to_excel(writer,sheet_name='reaction-left')
    # rrpd.to_excel(writer, sheet_name='reaction-right')











    # for i in root.iter():
    #     if i.tag == 'super-pathway-visualization':
    #         a = [f.tag for f in i.iter()][0:7]
    #
    #         for j in i.iter():
    #             if j.tag == 'cell-type':
    #                 celltag = []
    #                 celltext = []
    #                 for jj in j.iter():
    #                     celltag.append(jj.tag)
    #                     celltext.append(jj.text)
    #                 celltype.append(celltext)
    #                 celltypepd_col = celltag
    #         celltypepd = pd.DataFrame(celltype)
    #
    #         celltypepd.columns = celltypepd_col
    #         print(celltypepd)
    #             if j.tag == 'species':
    #                 spectag = []
    #                 spectext = []
    #                 for jj in j.iter():
    #
    #                     spectag.append(jj.tag)
    #                     spectext.append(jj.text)
    #                 print(spectext)
    #                 specpd.append(spectext)
    #                 specpd_col = spectag

            # spectypepd = pd.DataFrame(specpd)

            # spectypepd.columns = specpd_col

                # if j.tag == 'subcellular-location':
                #     subcelltag = []
                #     subcelltext = []
                #     for jj in j.iter():
                #         subcelltag.append(jj.tag)
                #         subcelltext.append(jj.text)
                #
                # if j.tag == 'tissue':
                #     tissuetag = []
                #     tissuetext = []
                #     for jj in j.iter():
                #         tissuetag.append(jj.tag)
                #         tissuetext.append(jj.text)
                #
                #
                # if j.tag == 'biological-state':
                #     biostag = []
                #     biostext = []
                #     for jj in j.iter():
                #         biostag.append(jj.tag)
                #         biostext.append(jj.text)
                #
                # if j.tag == 'compound':
                #     compoundpd_col  = [q.tag for q in j.iter()][0:29]
                #     bb = [q.text for q in j.iter()][0:29]
                #     compound.append(bb)
                # compoundpd = pd.DataFrame(compound)
                # compoundpd.columns = compoundpd_col
                #
                #
                # if j.tag == 'element-state':
                #     elestag = []
                #     elestext = []
                #     for jj in j.iter():
                #         elestag.append(jj.tag)
                #         elestext.append(jj.text)
                #     element_state.append(elestext)
                #     elementpd_col = elestag
                # element_statepd = pd.DataFrame(element_state)
                #
                # element_statepd.columns = elementpd_col
                #
                #
                # if j.tag == 'reaction-enzyme':
                #     reactetag = []
                #     reactetext = []
                #     for jj in j.iter():
                #         print(jj.tag)
                #         reactetag.append(jj.tag)
                #         reactetext.append(jj.text)
                #     reaction_enzyme.append(elestext)













                    # tissuetag = []
                    # tissuetext = []
                    # for jj in j.iter():
                    #     tissuetag.append(jj.tag)
                    #     tissuetext.append(jj.text)


#             if j.text == None:
#                 Text.append(' ')
#                 colist.append(j.tag)
#             else:
#
#                 Text.append(j.text.strip())
#                 colist.append(j.tag)
#             Q.append(Text)
#
#
# print(colist)
# Qpd = pd.DataFrame(Q)
# Qpd.columns = colist
# print('*******************')
# print(Qpd)





# print(Mpd)

# for i in root.iter():
#     # print(i.tag,'**********',i.text)
#     if i.tag == 'pathway':
#
#         for j in i.iter():
#
#             if (j.tag == 'sub-pathway'):
#                 s = []
#                 for jj in j.iter():
#                     s.append(jj.tag)
#                 print(s)


# for child in root:
#     # print(child.tag)      #  *.tag 是获取标签名字(字符串类型)
#
#     for node in child:
#         for r in node:





















