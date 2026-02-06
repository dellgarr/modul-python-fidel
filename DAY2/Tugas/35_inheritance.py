class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

# --- Contoh Penggunaan ---
# Membuat objek p1 dari class Person
p1 = Person("John", "Doe")

# Memanggil metode printname pada objek p1
p1.printname() 