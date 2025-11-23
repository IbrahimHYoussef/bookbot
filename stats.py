from typing import Dict,List,Any

def get_num_words(content:str)->str:
    words = content.split()
    return len(words)


def char_stats(content:str)->Dict[str,int]:
   content = content.lower()
   result = {}
   for char in content:
       if char in result:
           result[char] +=1
       else:
           result[char] =1
   return result

def sort_on(items):
    return items["num"]

def dict_counts(dict_chars:Dict[str,int])->List[Dict[str,Any]]:
    result:List=[]
    for char,count in dict_chars.items():
        result.append({"char":char,"num":count})
    result.sort(reverse=True,key=sort_on)
    return result





def print_stats(path:str,word_count:int,stats:List[Dict[str,Any]])->None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for stat in stats:
        if stat.get("char").isalpha() == False:
            continue 
        print(f"{stat.get("char")}: {stat.get("num")}")

    print("============= END ===============")
