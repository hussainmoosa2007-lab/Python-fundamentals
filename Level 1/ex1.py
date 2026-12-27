s = int(input("Enter the number of seconds: "))
h = s//3600
m = (s - h*3600)//60
s1 = s - ((h*3600) + (m*60))
print(h,"Hour(s)",",",m,"minute(s)","and," ,s1,"second(s)")
