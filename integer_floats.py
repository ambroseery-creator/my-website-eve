temp = 56.8926

q1 = int(temp + 0.5)
print("1.", q1)

q2 = int(temp * 100 + 0.5) / 100
print("2.", q2)

q3 = int(temp * 1000 + 0.5) / 1000
print("3.", q3)

q4 = int(temp * 10000 + 0.5) % 10000 / 1000
print("4.", q4)