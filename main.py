from stats import get_num_words, char_appear, list_of_dict
import sys

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
        return file_contents




def main():
    if len(sys.argv) < 2:
       print("Usage: python3 main.py <path_to_book>")
       sys.exit(1)
    else:
       
     book = get_book_text(sys.argv[1])
     words =get_num_words(book)
     char_count = char_appear(book)
     sorted_dics = list_of_dict(char_count)
     def sort_on(items):
      return items["num"]
     sorted_dics.sort(reverse=True,key=sort_on)
     print("============ BOOKBOT ============")
     print(f"Analyzing book found at {sys.argv[1]}...")
     print("----------- Word Count ----------")
     print(f"Found {words} total words")
     print("--------- Character Count -------")
     for item in sorted_dics:
      char = item["char"]
      count = item["num"]
      print(f"{char}: {count}")

   


main()