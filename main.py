""" import datetime """

#Funktsioonid
""" def say_hello():
    name = input("Enter your first name: ")
    hour = datetime.datetime.now().hour
    greeting = ""

    if hour < 12:
        greeting = "Good morning"
    elif hour < 18:
        greeting= "Good afternoon"
    else:
        greeting= "Good evening"

    print(f"{greeting}, {name}!")


say_hello()
 """

#OPTIMEERIME KOODI:
""" import datetime """
""" def get_greeting():
    hour = datetime.datetime.now().hour

    if hour < 12:
        return "Good morning"
    elif hour < 18:
        return "Good afternoon"
    else:
        return "Good evening"

def say_hello():
    name = input("Enter your first name: ")
    greeting = get_greeting()
 

    print(f"{greeting}, {name}!")


say_hello() """


#Kuidas anda sisendandmeid. Funktsioonis ei tohiks olla input.andmed võivad tulla kusagit mujalt.Funktsioonid on ainult toimingute kirjeldus.
""" import datetime
hour = datetime.datetime.now().hour
name = input("Enter your first name: ")



def get_greeting(daytime): #First_name and daytime on kirjelduse nimed

    if daytime < 12:
        return "Good morning"
    elif daytime < 18:
        return "Good afternoon"
    else:
        return "Good evening"


def say_hello(daytime, first_name):  #First_name and daytime on kirjelduse nimed
   
    greeting = get_greeting(daytime)
    
    print(f"{greeting}, {first_name}!")


say_hello(hour, name) """



# Kuidas puhastada kood ja võta andmed teistest failidest 

import datetime                     
from hello import say_hello                          #Sulge ei pane, sest sulud panevad koodi tööle. hello, on faili nimi. say_hello on kirjeldav osa.

hour = datetime.datetime.now().hour
name = input("Enter your first name: ")


say_hello(hour, name)