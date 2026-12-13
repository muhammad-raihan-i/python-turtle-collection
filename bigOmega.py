import turtle
t = turtle.Turtle()
t.speed(0) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
t.ht()
size=1
angle=30
modulus=2
phase=-15

def bigOmegaNaive(n):
  i=2
  result=0
  while(True):
    if(n==1):
      return result
    if(n%i==0):
      n=n/i
      result=result+1
      continue
    i=i+1
    
t.up()
t.left(180)
t.forward(0)
t.right(180)
t.down()
for i in range(1,10001):
  t.left(angle*(bigOmegaNaive(i)%modulus)+phase)
  t.forward(size)
