student_data={'id1':{"name":"John","age":10,"grade":"V",'subject_iteration':"Math,Science,English"},'id2':{"name":"Alice","age":10,"grade":"V",'subject_iteration':"Math,Science,English"},'id3':{"name":"Bob","age":10,"grade":"V",'subject_iteration':"Math,Science,English"},'id4':{"name":"John","age":10,"grade":"V",'subject_iteration':"Math,Science,English"}}
seen=set()
result={}
for sid,details in student_data.items():
    unique=(details['name'],details['age'],details['grade'],details['subject_iteration'])
    if unique not in seen:
        seen.add(unique)
        result[sid]=details
print(result)