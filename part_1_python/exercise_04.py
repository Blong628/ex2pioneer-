scores = [7.5, 8.0, 6.5, 9.0, 5.5, 8.5, 7.0, 9.5]
ds=[]
a=0
count1=0
maxd=scores[0]
mind=scores[0]
d1=0
for i in range(0,len(scores)):
    if(scores[i]>=8):
        count1=count1+1
    if(scores[i]>=7):
        ds.append(scores[i])
    a=a+scores[i]
    if (scores[i]>maxd):
       maxd=scores[i]
    if (scores[i]<mind): 
        mind=scores[i]
a= a/len(scores)
tang_dan=sorted(scores)
print(f"Điểm trung bình là: {a:.2f}")
print(f"Điểm cao nhất là: {maxd}")
print(f"Điểm thấp nhất là: {mind}")
print("Danh sách điểm tăng dần: ", *tang_dan)
print(f"số điểm từ 8 trở lên là: {count1}")
print("danh sách mới: ", *ds)



