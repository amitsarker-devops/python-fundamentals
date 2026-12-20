line = "Amit Sarker, amit@gmail.com, Dhaka"


name = line.split(",")[0].strip()
email = line.split(",")[1].strip()
city = line.split(",")[2].strip()


print(name)
print(email)
print(city)


words = ["Python", "is", "a", "programming", "language"]
sentence = " ".join(words)
print(sentence)


my_email = "my_email@gmail.com"
print("@" in my_email)