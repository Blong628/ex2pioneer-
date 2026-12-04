student={
        "name": "Dai",
        "age": 20,
        "scores": [8.0, 7.5, 9.0]
        }
print("tên sinh viên: ", student["name"])
print("điểm trung bình: " ,sum(student["scores"])/len(student["scores"]))
student["major"]="khê"
print("ngành học: ",student["major"])
student["age"]=21
print ("tuoi da thay doi: ",student["age"])
def abcd(student_dict):
    scores=student_dict.get("scores",[])
    if not scores:
        return 0.0
    return sum(scores)/len(scores)

print("điểm trung bình (hàm): ", abcd(student))