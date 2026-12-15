from turtle import*
class sprite(Turtle):
    def is_colide(self,sprite):
        dist = self.distance(sprite.xcor(),sprite.ycor())
        if dist < 30:
            return True 
        else:
            return False
    def __init__(self,x ,y ,color , shape ,step):
        super(). __init__()
        self.color(color)
        self.penup()
        self.shape(shape)
        self.step = step
        self.goto(x,y)
class Monster(sprite):
    def activate(self):
        scr = self.getscreen()
        scr.listen()
        scr.onkey(self.goleft,'a')
        scr.onkey(self.goRight,'d')
        scr.onkey(self.goDown,'s')
        scr.onkey(self.goUp,'w')
    def goRight(self):
        x,y = self.xcor(), self.ycor()
        self.goto(x + self.step, y)

    def goleft(self):
        x,y = self.xcor(), self.ycor()
        self.goto(x - self.step, y)

    def goDown(self):
        x,y = self.xcor(), self.ycor()
        self.goto(x , y - self.step)

    def goUp(self):
        x,y = self.xcor(), self.ycor()
        self.goto(x ,y + self.step)
class Enemy(sprite):
    def __init__(self,x,y,color,shape,step):
        super(). __init__(x,y,color,shape,step)
        self.set_move(x,y,-x,-y)
    def set_move(self,x_start,y_start,x_end,y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.goto(x_start,y_start)
        angle = self.towards(x_end,y_end)
        self.setheading(angle)
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end,self.y_end) < self.step:
            self.set_move(self.x_end,self.y_end,self.x_start,self.y_start)
SUPER_DUSY = Enemy(0,100,'light blue','circle',10)
DuH_MoNSTer = Monster(0,0,'green','arrow',10)
oPaSnIy_MoPs = Enemy(0,-100,'Moccasin','turtle',1)
BLak_BuLDog = Enemy(-100,-60,'black','square',1)
DuH_MoNSTer.activate()
total_score = 0
while True:
    oPaSnIy_MoPs.make_step()
    BLak_BuLDog.make_step() 
    if DuH_MoNSTer.is_colide(SUPER_DUSY):
        
        DuH_MoNSTer.goto(50,-150)
        total_score += 1
        print('Класс!Вы дошли',total_score)
    elif DuH_MoNSTer.is_colide(oPaSnIy_MoPs) or DuH_MoNSTer.is_colide(BLak_BuLDog):
        print('Поздравляем!ВЫ!Проиграли')
        DuH_MoNSTer.hideturtle()
        SUPER_DUSY.hideturtle()
        break
    elif total_score == 3:
        print('Поздравляем!Вы выиграли!')
        break
done()
