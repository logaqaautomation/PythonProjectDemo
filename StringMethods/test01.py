a = "My name is Loganathan"
b = a.upper()
print(b)

#----------------------------
print("-"*15)
a = "My name is Loganathan"
b = a.lower()
print(b)

#----------------------------
print("-"*15)
a = "My name is Loganathan"
b = a.swapcase()
print(b)

#----------------------------
print("-"*15)
a = "my naMe iS Loganathan 888999"
b = a.capitalize()
print(b)

#----------------------------
print("-"*15)
a = "Today is SaturDAY and waiting for a good movie in OTT"
b = a.title()
print(b)

#----------------------------
print("-"*15)
a = "Today is SaturDAY and waiting for a good movie in OTT"
b = a.islower()
print(b)

a = "apple banana"
b = a.islower()
print(b)

#----------------------------
print("-"*15)
a = "Today is SaturDAY and waiting for a good movie in OTT"
b = a.isupper()
print(b)

a = "APPLE BANANA"
b = a.isupper()
print(b)

#----------------------------
print("-"*15)
a = "Today is SaturDAY and waiting for a good movie in OTT"
b = a.istitle()
print(b)

a = "Today Is Saturday And Waiting For A Good Movie In Ott"
b = a.istitle()
print(b)

#----------------------------
print("-"*15)
a = "TodayIsSatuday"
b = a.isalpha()
print(b)

a = "Today22"
b = a.isalpha()
print(b)

#----------------------------
print("-"*15)
a = "TodayIsSatuday"
b = a.isalnum() # alpha bet or number
print(b)

a = "Today22"
b = a.isalnum()
print(b)

#----------------------------
print("-"*15)
a = "TodayIsSatuday999"
b = a.isnumeric()
print(b)

a = "99999"
b = a.isnumeric()
print(b)

#----------------------------
print("-"*15)
a = "I am going to learn python"
b = a.startswith('I am')
print(b)

a = "I am going to learn python"
b = a.startswith('am')
print(b)

#----------------------------
print("-"*15)
a = "I am going to learn python"
b = a.endswith('learn python')
print(b)

a = "I am going to learn python"
b = a.endswith('Javascript')
print(b)

#----------------------------
print("-"*15)
a = "I am going to learn python"
b = ('going to' in a)
print(b)

a = "I am going to learn python"
b = ('going into' in a)
print(b)

#----------------------------
print("-"*15)
a = "Aaa Bbb Ccc Bbb"
b = a.find('Bbb')
print(b)

b = a.find('Bbb',b+1)
print(b)
print("-"*15)
a = "I will .. I would ... I should ... I must"
index = 0
while(True):
    index = a.find('I',index)
    if index == -1:
        break
    print(index)
    index = index+1



a = "I am going to learn python"
b = a.find('test')
print(b)

#----------------------------
print("-"*15)
a = "    loganathan is here   "
b = a.strip()
print(b,end="**")
print()

#----------------------------
print("-"*15)
a = "    loganathan is here   "
b = a.lstrip()
print(b,end='**')
print()

#----------------------------
print("-"*15)
a = "    loganathan is here   "
b = a.rstrip()
print(b,end='**')
print()

#----------------------------
print("-"*15)
a = "    loganathan is here   "
b = a.replace(" ","")
print(b)

#----------------------------
print("-"*15)
a = "My name is loganathan"
b = a.split()
print(b)

#----------------------------
print("-"*15)
a = "My#name#is#loganathan"
b = a.split("#")
print(b)

#----------------------------
print("-"*15)
a = "My#name#is#loganathanlogtesting"
b = a.split("log")
print(b)

#----------------------------
print("-"*15)
a = ['L','O','G','A']
b = '_'.join(a)
print(b)

#----------------------------
print("-"*15)
a = 'LOGA'
b = ' '.join(a)
print(b)

#----------------------------
print("-"*15)
name = "Loga"
course = 'Python'

str1 = "Loga is learning Python"
print(str1)

str1 = f"{name} is learning {course}"
print(str1)

str1 = "{} is learning {}".format('Ravi','Javascript','More')
print(str1)

str1 = "{name} is learning {course}".format(course='js', name='Amit')
print(str1)



