def get_num_words(book):
    book_in_list = book.split()
    count = 0
    for i in range(0,len(book_in_list)):
        count += 1

    return count

def char_appear(book):
    book = book.lower()
    char_count = {}
    for char in book:
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    return char_count

def list_of_dict(dicts):
     list_of_dic = []
     for dic in dicts:
          dics = {}
          value = dicts[dic]
          dics["char"] = dic
          dics["num"] = value
          list_of_dic.append(dics)
     return list_of_dic
          
