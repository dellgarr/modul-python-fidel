import turtle

def draw_rectangle(t, width, height):
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)

def draw_triangle(t, side):
    for _ in range(3):
        t.forward(side)
        t.left(120)

def draw_trapezium(t, base1, base2, height):
    # Asumsi trapezium sama kaki
    angle = 70 # Contoh sudut
    t.forward(base1)
    t.left(180 - angle)
    t.forward(height / (math.sin(math.radians(angle))))
    t.left(180 - angle)
    t.forward(base2)
    t.left(180 - angle)
    t.forward(height / (math.sin(math.radians(angle))))
    t.left(180 - angle) # Kembali ke orientasi awal

def draw_parallelogram(t, base, height):
    angle = 60 # Contoh sudut
    t.forward(base)
    t.left(180 - angle)
    t.forward(height)
    t.left(angle)
    t.forward(base)
    t.left(180 - angle)
    t.forward(height)
    t.left(angle)

def draw_rhombus(t, side, angle):
    for _ in range(2):
        t.forward(side)
        t.left(angle)
        t.forward(side)
        t.left(180 - angle)

# Pengaturan
screen = turtle.Screen()
t = turtle.Turtle()
t.speed(1)

# Menggambar
t.penup()
t.goto(-200, 150)
t.pendown()
draw_rectangle(t, 100, 50)

t.penup()
t.goto(50, 150)
t.pendown()
draw_triangle(t, 80)

# Tambahkan impor math jika diperlukan untuk trapezium/jajar genjang akurat
import math 
t.penup()
t.goto(-200, -50)
t.pendown()
draw_parallelogram(t, 100, 60)

t.penup()
t.goto(50, -50)
t.pendown()
draw_rhombus(t, 70, 70)


turtle.done()