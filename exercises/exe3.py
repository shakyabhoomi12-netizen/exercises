i = input("Do you want to do coding or dedecoding: ")
if(i=="coding"):
  a=input("Enter the string to coding: ")
  if(len(a)>=3):
    k=a[0]
    a=a[1:]+k
    a="wew"+a+"hdf"
    print(a)
  elif(len(a)<3):
    a=a[::-1]
    print(a)
elif(i=="decoding"):
   a=input("Enter the string to decoding: ")
   if(len(a)>=3):
     a=a[3:-3]
     h=a[-1]
     a=a[-1]+a[0:-1]
     print(a)
   elif(len(a)<3):
      a=a[::-1]
      print(a)