name = "  JOHn  ."
clean_name = name.strip(" .").lower()
print("1.", clean_name)

sentence_one = "The Dog Breed is German Shepherd"
print("2a.", sentence_one[8:23])

sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"
print("2b.", sentence_two[16:30])

sentence = "The lazy dog; ran so fast; it hit the wall."
parts = sentence.split(";")
print("3.", parts)
print("   Length:", len(parts))

first_name = "  Joh.n"
last_name = "   Do,e"
first_clean = first_name.replace(".", "").strip()
last_clean = last_name.replace(",", "").strip()
full_name = first_clean + " " + last_clean
print("4.", full_name)

r = '["E","W","C"]'
result = r.strip("[]").replace('"', "").replace(",", "")
print("5.", result)