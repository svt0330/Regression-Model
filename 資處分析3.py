# -*- coding: utf-8 -*-
"""
Created on Thu Oct 19 09:54:45 2023

@author: user
"""

import statistics

x = input("Please input x： ")
y = input("Please input y： ")
s=0
t=0

list_a=[int(n) for n in x.split()]
list_b=[float(n) for n in y.split()]

name1 = statistics.mean(list_a)
name2 = statistics.mean(list_b)

for i in list_a:
    a = ((i-name1)**2)
    s += a
    
    
for n in range (len(list_a)):
    f = list_a[n]-name1
    g = list_b[n]-name2
    b = f*g
    t += b
        

b1 = s/t
b0 = name2-b1*name1
print("Regression Model：y=",b1,"x+",b0)


ssr = 0
sst = 0
for i in range(len(list_a)):
    y_pred = b0 + b1*list_a[i]
    ssr += (y_pred - name1) ** 2
    sst += (list_b[i] - name2) ** 2
    
R_square=ssr/sst
print("R_square ：",R_square)

se = 0
for i in range(len(list_a)):
    y_pred = b0 + b1*list_a[i]
    se += (list_b[i] - y_pred) ** 2

se = (se / (len(list_a) - 2)) ** 0.5
print("Standard Error of the Estimate：",se)


    



