def get_num_words (text):
    words = text.split()
    return len(words)

def character_count(text):
    chars = {}
    for char in text.lower():
        if char in chars:
            chars[char] += 1
        else: 
            chars[char] = 1      
    return chars


def che_time(che_count):
    new2 = []
    for cher in che_count:
        if cher.isalpha():
            new2.append({"char": cher, "num": che_count[cher]})
    return new2


def sort_character(che_count):
    def sort_on(items):
        return items["num"]

    chars = che_time(che_count)
    chars.sort(reverse=True, key=sort_on)
    return chars
