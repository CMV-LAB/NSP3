#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 12:20:26 2025

@author: urvashibhardwaj
"""


inputfile1 = 'Users/Urvashi/NSP3/File.txt'
inputfile2 = "Users/Urvashi/NSP3/ELM_NSP3.xlsx"
import pandas as pd
from tqdm import tqdm
def read_input_file(inputfile1):
    data_list = []
    sequence_list = []
    with open (inputfile1) as rf:
       for i in rf:
           if i[0]== ">":
               i = i.rstrip(" ").split(" ")[0]
               
               if len(sequence_list)!=0:
                   data_list.append("".join(sequence_list))
               sequence_list.clear()
               data_list.append( i)

           else:
               i = i.rstrip("\n")
               sequence_list.append(i)
       else:
             data_list.append("".join(sequence_list))
    dictionary = {data_list[i]:data_list[i+1] for i in range(0,len(data_list),2) }        
    return dictionary
    


data=read_input_file("/Users/Urvashi/NSP3/Finalfile_50len.txt")
data


#with open ("/Users/neha/Documents/Urvashi_2022/ORF1ab_Urvashi_8july2022/Processed_file_18July2022.txt","w") as wf:
#    for i,j in data.items():
#        wf.write(i+ "\n")
#        wf.write(j+"\n")
#        




def reading_excel_file(inputfile2):
    
    df = pd.read_excel(inputfile2)
    df1 = df.drop_duplicates()
    df1["POSITION"] = df1 ["POSITION"].str.strip("[A] ")
    Position = df1["POSITION"].to_list()
    Motif = df1["INSTANCE"].to_list()
    return Position, Motif


Position,Motif = reading_excel_file("/Users/Urvashi/NSP3/ELM_NSP3.xlsx")


def finding_motif(data):

    dictionary_motif = []
    
    for i,j in tqdm(data.items()):
        match_motif = []
        match_motif.append(i)
        for k in range(len(Position)):
            #print(k)
            y,z = Position[k].split("-")
            y,z = int(y),int(z)
            print(y,z)
            print(j[y-1:z])
            if j[y-1:z] == Motif[k]:
                match_motif.append(1)
                #print(1)
            else:
                match_motif.append(0)
        dictionary_motif.append(match_motif)
    return dictionary_motif        

Motif_result = finding_motif(data)


def creating_dataframe(Motif_result):
    df2=pd.DataFrame(Motif_result)
    Dict1={}
    Dict1[0] = "Accession Number"
    for i in range(len(Motif)):
        Dict1[i+1] = Motif[i]
    df2.rename(columns=Dict1,inplace=True)
    return df2

df2 = creating_dataframe(Motif_result)
df2.to_csv('/Users/Urvashi/NSP3/ConfirmedMotifs_found.csv',index = None)



df2 = df2.set_index(["Accession Number"])
Columns = list(df2.columns)
df2["RGD"].value_counts()
Columns = list(set(Columns))



List_count = []
for i in Columns:
   a = df2[i].sum()
   if not isinstance(a,pd.Series):
        List_count.append([i,a])
   else:
       b = a.to_list()
       for j in b:
           List_count.append([i,j])
print(List_count)

List_dataframe = pd.DataFrame(List_count,columns = ["Motif","Count"])
final_df = List_dataframe.sort_values(by=['Count'], ascending=False)


final_df.to_csv("/Users/Urvashi/NSP3/Count.csv",index = False)