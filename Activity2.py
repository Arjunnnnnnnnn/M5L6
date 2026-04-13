print('\tWELCOME TO FLASHCARD CREATOR')
class flashcard:
        def __init__(self, x, y):
            self.x=x
            self.y=y
        def __str__(self):
            return f'{self.x} : {self.y}'

list1=[]

while True:
    x=input('Enter a word for the flashcard : ')
    y=input('Enter its meaning : ')
    obj=flashcard(x,y)
    list1.append(obj)
    
    t=int(input('Type 1 for adding flashcard, 0 to stop : '))
    if t==0:
         break
    
print('Your flashcards are: ')
for i in list1:
     print (i)

