import datetime

now = datetime.datetime.now()

#print(now)- kuvab kõik väärtused
print(now.year) #kuvab praeguse aasta
print(now.month) #Kuvab kuu (1-12)
print(now.day) #kuupäeva
print(now.hour) #Kuvab tunni


#Kuupäeva vormindamine sõnadega strftime("%A") - Pikalt, kui tahta kolme tähega siis ("%a")
weekday = now.strftime("%A")
print(weekday)


