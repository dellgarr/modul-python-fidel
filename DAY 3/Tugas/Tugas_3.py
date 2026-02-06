import turtle
# --- Setup Jendela ---
screen = turtle.Screen()
screen.setup(width=500, height=400)
screen.bgcolor("white")
screen.title("Bendera Terbalik Dengan Garis Tepi")

# --- Setup Turtle Pen ---
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# --- Definisikan Warna dan Dimensi ---
RED = "#FF0000"
WIDTH = 450
HEIGHT = 300
HALF_HEIGHT = HEIGHT / 2

# --- Mulai Menggambar ---

# 1. Gambar dan isi persegi panjang PUTIH (bagian atas)
pen.penup()
pen.goto(-(WIDTH / 2), 0)
pen.pendown()
pen.color("white")
pen.begin_fill()
for _ in range(2):
    pen.forward(WIDTH)
    pen.left(90)
    pen.forward(HALF_HEIGHT)
    pen.left(90)
pen.end_fill()

# 2. Gambar dan isi persegi panjang MERAH (bagian bawah)
pen.penup()
pen.goto(-(WIDTH / 2), -HALF_HEIGHT)
pen.pendown()
pen.color(RED)
pen.begin_fill()
for _ in range(2):
    pen.forward(WIDTH)
    pen.left(90)
    pen.forward(HALF_HEIGHT)
    pen.left(90)
pen.end_fill()

# 3. Tambahkan GARIS TEPI HITAM di sekeliling bendera
pen.penup()
# Pindah ke sudut kiri bawah seluruh area bendera
pen.goto(-(WIDTH / 2), -HALF_HEIGHT)
pen.pendown()
pen.color("black") # Set warna garis menjadi hitam
pen.width(3)       # Set ketebalan garis (3 piksel)

# Gambar garis luar
for _ in range(2):
    pen.forward(WIDTH)
    pen.left(90)
    pen.forward(HEIGHT) # Tinggi penuh
    pen.left(90)

# --- Tahan Jendela Terbuka ---
turtle.done()  
