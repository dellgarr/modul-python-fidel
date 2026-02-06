import turtle

def gambar_motor():
    screen = turtle.Screen()
    screen.setup(600, 400)
    t = turtle.Turtle()
    t.speed(5)
    t.pensize(3)

    # Fungsi untuk membuat roda
    def buat_roda(x, y):
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.color("black", "gray")
        t.begin_fill()
        t.circle(30)
        t.end_fill()

    # Gambar Roda Belakang & Depan
    buat_roda(-100, 0)
    buat_roda(100, 0)

    # Gambar Rangka/Body Sederhana (Sekarang Warna Merah)
    t.penup()
    t.goto(-100, 30) # Dari as roda belakang
    t.pendown()
    t.color("red") # Mengubah warna dari blue ke red
    t.begin_fill()
    t.goto(-120, 80)  # Bagian belakang/jok
    t.goto(20, 80)    # Tangki
    t.goto(100, 30)   # Ke roda depan
    t.goto(-100, 30)  # Kembali
    t.end_fill()

    # Gambar Stang
    t.penup()
    t.goto(80, 70)
    t.pendown()
    t.color("black")
    t.goto(110, 110)
    t.goto(90, 110)

    t.hideturtle()
    turtle.done()

gambar_motor()
