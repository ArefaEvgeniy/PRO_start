import re


text = "Data: 2023-01-01, new data: 2023-02-15, old data: 2023-03-30 1901-23-09 2023-11-41 3023-12-31"

print(re.findall(r'\d{4}-\d{2}-\d{2}', text))
print(re.findall(r'[1-2]\d{3}-[0-1][0-9]-[0-3][0-9]', text))
print(re.findall(r'[1-2]\d{3}-([0-1][0-9])-[0-3][0-9]', text))

text = "color colour colur colouur colouuur colr"
print(re.findall(r'col(?:ou)?r', text))


text = "skf jksd kln aircraft ldnflk skf airplane ldnflk ldnflk jet  skf dfm nk lmlk  s,fnfdlkgnf"
print(re.findall(r'\bair(?:craft|plane)|jet\b', text))
print(re.findall(r'\bair(craft|plane)|jet\b', text))
print(re.findall(r'\Askf', text))
