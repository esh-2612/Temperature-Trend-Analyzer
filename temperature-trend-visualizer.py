import matplotlib.pyplot as p #importing pyplot
import numpy as np #importing numpy

hours=int(input("Enter the observation time period(in hours) : ")) #to input observation period from user

tp=[]
temp=[]
for i in range(hours): #loop to take hourly temperature value
    t = float(input(f"Enter the temperature at hour {i+1} : "))
    temp.append(t)
    tp.append(i+1)

sum=0
for i in temp : #loop to calculate sum
    sum=sum+i
avg=sum/hours #to calculate average temperature values
print(f"Average Temperature : {avg} degrees Celsius")
print(f"Maximum Temperature : {max(temp)} degrees Celsius")
print(f"Minimum Temperature : {min(temp)} degrees Celsius")

for i in range(hours): #loop to check if the temperatures are below limit
    if temp[i]>57 :
        print("HIGH TEMPERATURE ALERT!!\nTemperature reached beyond 57 degrees Celcius at hour ",(i+1),"\n")
        #to issue alert if the temperature exceeds 57 degrees

time=np.array(tp)
temperature=np.array(temp)

p.plot(time,temperature,marker="o")
p.title("Temperature Trend Analysis")
p.xlabel("Time[in hrs]")
p.ylabel("Temperature[in degrees Celcius]")

p.show()

p.savefig("Temperature_Trend_Analysis.png")

with open("Temperature_Trend_Analysis.txt","w") as f:
    f.write("Temperature Trend Analysis\n")
    f.write(f"Average Temperature : {avg} degrees Celsius\n")
    f.write(f"Maximum Temperature : {max(temp)} degrees Celsius\n")
    f.write(f"Minimum Temperature : {min(temp)} degrees Celsius\n")
    for i in range(hours):
        if temp[i] > 57:
            f.write(f"HIGH TEMPERATURE ALERT!!\nTemperature reached beyond 57 degrees Celcius at hour {i+1}\n")