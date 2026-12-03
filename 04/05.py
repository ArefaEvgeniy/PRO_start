import re


text = ("dsfkj erlkgn kj, s rskln, dfg abs.tgest@gmail.ru, sdfe df sdv fadmin@i.ua, "
        "dfgd dfg dsb test.first@test.org dfslkjkl  mn kdsjn test@gmail.r jdsbfhj bj")

result = re.findall(r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b', text)
print(result)

