class MyStr(str):

    def __iter__(self):
        self._value = self.split()
        self._index = 0
        return self

    def __next__(self):
        if self._index < len(self._value):
            result = self._value[self._index].title()
            result = result.replace(",", "").replace(".", "")
            self._index += 1
            return result
        else:
            raise StopIteration


my_str = MyStr("This is a sample, string FOR testing.")


for item in my_str:
    print(item)
