class HashTable:
    def __init__(self, size=7):
        self.data_map = [None] * size

    def __hash(self, key):
        my_hash = 0
        for letter in key:
            my_hash = (my_hash + ord(letter) * 23) % len(
                self.data_map
            )  # 23 can be replaced by any prime number
        return my_hash

    def print_table(self):
        for i, val in enumerate(self.data_map):
            print(i, ": ", val)

    def set_item(self, key, value):
        # computes the address
        index = self.__hash(key)
        # initialize empty list in the address (if it hasn't already been created)
        if self.data_map[index] == None:
            self.data_map[index] = []
        # put the key-value pair in this empty list
        self.data_map[index].append([key, value])

    def get_item(self, key):
        index = self.__hash(key)
        # look if there are key-value pairs at this address
        if self.data_map[index] is not None:
            # loop through items in this address
            for i in range(len(self.data_map[index])):
                # see if there is a match:
                if self.data_map[index][i][0] == key:
                    return self.data_map[index][i][1]
        return None

    def keys(self):
        # initialize empty list to put the keys in
        all_keys = []
        # move through the data map list
        for i in range(len(self.data_map)):
            # move through the items in this address (if there are any)
            if self.data_map[i] is not None:
                for j in range(len(self.data_map[i])):
                    all_keys.append(self.data_map[i][j][0])
        return all_keys


ht = HashTable(7)
ht.set_item("Athens", 2)
ht.set_item("Thessaloniki", 5)
ht.set_item("Volos", 14)
ht.set_item("Heraklion", 42)
ht.print_table()

# print(ht.get_item('Volos'))
# print(ht.get_item('Chania'))

print(ht.keys())
