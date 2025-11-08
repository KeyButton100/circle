import pgzrun, random
WIDTH,HEIGHT=500,500
TITLE="Gradient"
print("Hello world.")
def draw():
    print("draw")
    radius=250
    r=0
    g=255
    b=random.randint(0,255)
    for i in range(35):
      screen.draw.circle((250,250), radius, (r,g,b))
      r+=15
      g-=15
      if g<0:
        g=255
      if r>255:
        r=0
      radius-=10
    

pgzrun.go()