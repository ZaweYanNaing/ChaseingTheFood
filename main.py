import turtle
import random
print(random.randint(10,30))

#Screen
screen=turtle.Screen()
screen.title("Chase the Food")

#Player
player=turtle.Turtle()
player.shape('turtle')
player.color("Red")
player.penup()
player.goto(120,0)

#Score
score=0
pen=turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.goto(260,300)

def update_Score():
    pen.clear()
    pen.write(f'Score : {score}', font=("Arial", 16, "bold"))

#Movement
def move_up():
    player.sety(player.ycor()+20)

def move_down():
    player.sety(player.ycor()-20)

def move_left():
    player.setx(player.xcor()-20)

def move_right():
    player.setx(player.xcor()+20)

screen.listen()
screen.onkeypress(move_up,"Up")
screen.onkeypress(move_down,"Down")
screen.onkeypress(move_left,"Left")
screen.onkeypress(move_right,"Right")


#Food
food=turtle.Turtle()
food.shape('circle')
food.color("Green")
food.penup()

def food_move():
    x = random.randint(-250, 250)
    y = random.randint(-250, 250)
    food.goto(x, y)

food_move()
update_Score()
while True:
    screen.update()
    distance=player.distance(food)
    if distance<30:
        score+=1
        food_move()
        update_Score()
