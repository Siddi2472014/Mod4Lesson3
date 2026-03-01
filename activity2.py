the_original_dict={'codingal': '2', 'is': '2', 'the': '2', 'best': '2', 'platform': '1'}
count=0
K=2
for i in the_original_dict:
    if the_original_dict[i]==str(K):
        count+=1
print(f"The frequency of K is {count}")