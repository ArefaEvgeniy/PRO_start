import re


text = "a ab abb abbb abbbb"
result = re.findall(r'ab{1,}', text)
print(result)

# * - {0,}
# + - {1,}
# ? - {0,1}

result = re.findall(r'ab*', text)
print(result)

result = re.findall(r'ab+', text)
print(result)

result = re.findall(r'ab?', text)
print(result)

text = "<b>bold</b><b>main3</b><i>italic</i><b></b><u>underline</u><b>ret_cat77</b>"
result = re.findall(r'<b>.*</b>', text)
print(result)

result = re.findall(r'<b>.*?</b>', text)
print(result)

result = re.findall(r'<b>.+?</b>', text)
print(result)

result = re.findall(r'<b>[^<]+?</b>', text)
print(result)

text = "aa bbb ab abab abbb bbbba abababab ababab"
result = re.findall(r'(ab)+', text)
print(result)

text = "My name is Alex. I am 25 years old. Alex is good name."
result = re.findall(r'My name is (\w+)', text)
print(result)

text = "My name is Alex. I am 25 years old. My surname is Black"
result = re.findall(r'My name is (\w+).*I am (\d+).*My surname is (\w+)', text)
print(result)

result = re.search(r'My name is (\w+).*I am (\d+).*My surname is (\w+)', text)
print(result)
print(result.group(0))
print(result.group(1))
print(result.group(2))
print(result.group(3))
print(result.group())
