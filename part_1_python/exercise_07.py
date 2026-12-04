dayso=[123,123,123,123,123,123]
if len(dayso)==0:
    print("Danh sách rỗng")
else:
    lonnhat=max(dayso)
    daysomoi=[x for x in dayso if x!=lonnhat]
    if(len(daysomoi)==0):
        print("danh sách có ít hơn 2 giá trị phân biệt")
    else:
        print("giá trị lớn thứ 2 là: ",max(daysomoi))