#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Sep  2 12:26:54 2025

@author: urvashibhardwaj
"""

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
    dictionary = {data_list[i]:data_list[i+1] for i in range(0,len(data_list),2)} 
    return dictionary
    


data=read_input_file("/Users/Urvashi/NSP3/Ref.fasta")
data


list1=[]
dict1={}
count=0
for i,j in data.items():
    a= j.find("RGD")
    list1.append(a)
    if a != -1:
        count+=1
        dict1[i]=j[a-50:a+53]
    else:
        dict1[i]=""
perc=count/len(data)*100
    


count2=0
for i,j in dict1.items():
    a= j.find("RGD")
    if a != -1:
        count2+=1
        
perc2=count2/len(dict1)*100
        


with open("/Users/Urvashi/NSP3/RGD_percentage.csv", "w")as file:
    print(f"{perc:.2f}%", file=file)
    print(f"{perc2:.2f}%", file=file)
        
        
        



