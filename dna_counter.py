# DNA Base Counter

sequence = input("Enter a DNA sequence: ")

sequence = sequence.upper()

a_count = sequence.count("A")
t_count = sequence.count("T")
g_count = sequence.count("G")
c_count = sequence.count("C")

print("A:", a_count)
print("T:", t_count)
print("G:", g_count)
print("C:", c_count)