
from stats import get_num_words,char_stats,dict_counts,print_stats
import sys


def get_book_text(filepath:str)->str:
    with open(filepath) as f:
        file_content = f.read()
    return file_content


def main():

    # get path

    if len(sys.argv)!=2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    path= sys.argv[1]
    
    content = get_book_text(path)
    num_words = get_num_words(content)
    char_dict = char_stats(content)
    dc=dict_counts(char_dict)
    print_stats(path,num_words,dc)



if __name__ == "__main__":
    main()
