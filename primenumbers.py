#n=int(input("enter a number"))
#for i in range(2,n+1):
    #count=0
    #for j in range(1,i+1):
        #if i%j==0:
            #count+=1
    #if count==2:
      # print(i)


n=int(input("entetr a number"))
for i in range(2,n+1):
    for j in range(2,i):
        if i%j==0:
            break
    else:
        print(i)