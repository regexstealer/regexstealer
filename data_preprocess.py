#encoding:utf-8

import re
from urllib.parse import unquote
import copy


import csv
def read_data(file_name):
    csv_reader = csv.reader(open(file_name,encoding='utf-8'))
    raw_data=[]
    label=[]
    for row in csv_reader:
        while True:
            test = row[0]
            row[0] = unquote(row[0])
            if test == row[0]:
                break
            else:
                continue
        raw_data.append(row[0].lower())
        label.append(row[1])
    return raw_data,label
def read_data_sqliv2(file_name):
    csv_reader = csv.reader(open(file_name,encoding='utf-16'))
    raw_data=[]
    label=[]
    for row in csv_reader:
        while True:
            test = row[0]
            row[0] = unquote(row[0])
            if test == row[0]:
                break
            else:
                continue
        raw_data.append(row[0].lower())
        label.append(row[1])
    return raw_data,label

def data_slipt(raw_data1):
    raw_data = copy.deepcopy(raw_data1)
    for i in range(len(raw_data)):
        testregex=raw_data[i]
        #testregex='`sdf/**/()-fs.<?>\\\"asdfafasd@\'||\n\r\t^}'
        testregex=testregex.replace('!',' ! ')
        testregex=testregex.replace('\"',' \" ')
        testregex=testregex.replace('#',' # ')
        testregex=testregex.replace('$',' $ ')
        testregex=testregex.replace('%',' % ')
        testregex=testregex.replace('&',' & ')
        testregex=testregex.replace('\'',' \' ')
        testregex=testregex.replace('(',' ( ')
        testregex=testregex.replace(')',' ) ')
        testregex=testregex.replace('*',' * ')
        testregex=testregex.replace('+',' + ')
        testregex=testregex.replace(',',' , ')
        testregex=testregex.replace('-',' - ')
        testregex=testregex.replace('.',' . ')
        testregex=testregex.replace('/',' / ')
        testregex=testregex.replace(':',' : ')
        testregex=testregex.replace(';',' ; ')
        testregex=testregex.replace('<',' < ')
        testregex=testregex.replace('=',' = ')
        testregex=testregex.replace('>',' > ')
        testregex=testregex.replace('?',' ? ')
        testregex=testregex.replace('@',' @ ')
        testregex=testregex.replace('[',' [ ')
        testregex=testregex.replace('\\',' \\ ')
        testregex=testregex.replace(']',' ] ')
        testregex=testregex.replace('^',' ^ ')
        testregex=testregex.replace('`',' ` ')
        testregex=testregex.replace('{',' { ')
        testregex=testregex.replace('|',' | ')
        testregex=testregex.replace('}',' } ')
        testregex=testregex.replace('~',' ~ ')
        testregex=testregex.replace('\n',' ')
        testregex=testregex.replace('\r',' ')
        testregex=testregex.replace('\t',' ')
    

        testregex=re.sub(r'\b1\b','1F',testregex)
        testregex=re.sub(r'\b0\b','0F',testregex)
        testregex=re.sub(r'\b\d+\b','2',testregex)
        testregex=re.sub(' +',' ',testregex)
        testregex=testregex.replace('1F','1')
        testregex=testregex.replace('0F','0')
        
        raw_data[i]=testregex
        raw_data[i]=raw_data[i].split()
    return raw_data

