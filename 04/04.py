import re


text = "My name is Alex. I am 25 years old. My surname is Black"
result = re.match(r'I am \d+', text)
if result:
    print(result.group())

print("--------------------")
result = re.match(r'.*I am \d+', text)
print(result)
if result:
    print(result.group())

print("--------------------")
result = re.search(r'I am \d+', text)
if result:
    print(result.group())

print("--------------------")
text = "Python,Java,JavaScript;PHP C++,C#;C,Go,Ruby Swift"
print(re.split(r'[;, ]', text))

print("--------------------")
print(re.sub(r'\w+', 'Python', text))

pattern = re.compile(r'[;, ]')

print(pattern.split(text))
print(pattern.sub(' ', text))
print(pattern.findall(text))
