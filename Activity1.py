class a:
    def __init__(self, x):
        self.x=x
            
    def __lt__(self, other):
        if self.x<other.x:
            return other.x, 'is greater.'
        else:
            return self.x, 'is greater.'
    def __eq__(self, other):
        if self.x==other.x:
            return ('Both are equal.')
        else:
            return ('Not equal.')

ob1=a(int(input('Enter a number : ')))
ob2=a(4)
print(ob1<ob2)
print(ob1==ob2)