import re


text = "Python is a high-level, interpreted programming language. I'm learning python"
result = re.findall(r'Python', text)
print(result)

text_2 = "cat cot cut c.t c**t tic toc"
result_2 = re.findall(r'c.t', text_2)
print(result_2)

text_3 = "cat cot cut c.t c**t tic toc coat"
result_3 = re.findall(r'c[ao]t', text_3)
print(result_3)

text_4 = "cat2 cat1 cat5 cat 66 cat cat777 cat3 cat007 cat999"
result_4 = re.findall(r'cat[0-9]', text_4)
print(result_4)

text_5 = "cat2 cat1 cat5 cat 66 cat cat777 cat3 cat007 cat999"
result_5 = re.findall(r'cat[0-9][0-9]', text_5)
print(result_5)

text_6 = "cat2 cat1 cat5 cat 66 cat cat777 cat3 cat007 cat999 cats catZ catat catZ catz catA"
result_6 = re.findall(r'cat[A-z]', text_6)
print(result_6)

text_7 = "cat2 cat1 cat5 cat 66 cat cat777 cat3 cat007 cat999 cats catZ catat catZ catz catA"
result_7 = re.findall(r'cat[a-zA-Z]', text_7)
print(result_7)

text_8 = "cat2 cat1 cat5 cat 66 cat cat777 cat3 cat007 cat999 cats catZ catat catZ catz catA"
result_8 = re.findall(r'cat[a-zA-Z0-9]', text_8)
print(result_8)

text_9 = "cat2 cat1 cat5 cat 66 cat cat777 cat3A cat007 cat999 cats catZ catat catZ catz catA"
result_9 = re.findall(r'cat[0-9][^0-9]', text_9)
print(result_9)

text_10 = "cat2 cat1 cat5 cat 66 cat cat777 cat3A cat007 cat999 cats catZ catat catZ catz catA"
result_10 = re.findall(r'cat[0-9][^0-9 ]', text_10)
print(result_10)

text_11 = "cat2 cat1 cat5 cat 66 cat cat777 cat3A cat007 cat999 cats catZ catat catZ catz catA"
result_11 = re.findall(r'cat\d\D', text_11)
print(result_11)

text_12 = "cat catterpiller retcatfog doccat cat"
result_12 = re.findall(r'\bcat\b', text_12)
print(result_12)

text_13 = "cat catterpiller retcatfog doccat cat"
result_13 = re.findall(r'\bcat', text_13)
print(result_13)
