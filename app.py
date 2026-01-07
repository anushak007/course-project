import sys

if len(sys.argv) == 7:
    name = sys.argv[1]
    dept = sys.argv[2]
    sem = sys.argv[3]
    m1 = int(sys.argv[4])
    m2 = int(sys.argv[5])
    m3 = int(sys.argv[6])
else:
    name = "Anusha"
    dept = "BCA"
    sem = 3
    m1, m2, m3 = 99, 98, 90 
scores = [m1, m2, m3]
total = sum(scores)
avg = total / 3

def grade(avg):
    if avg >= 90: return "S"
    if avg >= 80: return "A"
    if avg >= 65: return "B"
    if avg >= 50: return "C"
    if avg >= 40: return "D"
    return "F"

print("\n--- Result ---")
print("Name:", name)
print("Dept:", dept)
print("Semester:", sem)
print("Average:", avg)
print("Grade:", grade(avg))
