# # sum=0
# # for i in range(1,11):
# #     sum=sum+i
# # # print(sum)
# name=input("ENter your name: ")
# for letter in name:
#     print(letter)

string=input("Enter a word :")
count=0
for letter in  string:
    if letter in "aeiouAEIOU":
        count=count+1
print("Number of vowels=",count) #check it once