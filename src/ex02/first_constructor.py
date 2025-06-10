#!/usr/bin/env python3
import sys
import os


class Research:
    
    def __init__(self, name_path):
        self.name_path = name_path
        
    def reading_file_and_print(self):
        
        if not os.path.isfile(self.name_path):
            raise Exception("Ошибка, нет файла")
        
        with open(self.name_path,"r",encoding="utf-8") as f:
            all_lines = f.readlines()
        
        if len(all_lines) < 1:
            raise Exception("Ошибка, файл пустой")
        
        header = all_lines[0].strip().split(',')
        if len(header) != 2 or header != ['head','tail']:
            raise Exception("Ошибка хедера")
        
        for i in all_lines[1:]:
            j = i.strip().split(',')
            if len(j) != 2 or j not in [['0','1'],['1','0']]:
                raise Exception("Ошибка при чтении тела файла")
            
        return all_lines
            
        
        
        
        
def main():
    if len(sys.argv) != 2:
        print('Ошибка: вводи один аргумент')
        return
    
    name_path = sys.argv[1]
    object_classa = Research(name_path)    
    
    try:
        file_reading_text = object_classa.reading_file_and_print()
        print(''.join(file_reading_text))
    except Exception as error:
        print(f'Ошибка: {error}')
        
        
        
    
if __name__ == '__main__':
    main()