#!/usr/bin/env python3
import sys
import os

class Research:
    '''Основной класс читаем файл и куча проверок'''
    def __init__(self, name_path):
        self.name_path = name_path

    def file_reader(self, has_header = True) -> list:
        '''Отлавливает ошибки, считывает файл, возвращает список списков нулей и единиц'''        
        if not os.path.isfile(self.name_path):
            raise Exception("Файл для считывания не найден")
        
        with open(self.name_path, "r", encoding="utf-8") as file:
            all_lines = file.readlines()

        if len(all_lines) < 1:
            raise Exception("пустой файл")
        
        header = all_lines[0].strip().split(',')
        if len(header) !=2 or header != ['head','tail']:
            has_header = False 
        
        for i in all_lines[1:]:
            body = i.strip().split(',')
            if len(body) != 2 or body not in [['0','1'],['1','0']]:
                raise Exception("Тело файла не соответствует стандарту")

        result = []    
        if has_header == True:
            return [list(map(int, i.strip().split(","))) for i in all_lines[1:]]
        else:
            return [list(map(int, i.strip().split(","))) for i in all_lines]
    
    class Calculations:
        '''Считаем количество орла и решки и процентовку их'''
        def count(self, file_reading_text) -> list:
            return [sum([i[0] for i in file_reading_text]), sum([i[1] for i in file_reading_text])]
        
        def fractions(self, all_lines, counts) -> list:
            #one_procent = counts[0] / len(all_lines) * 100
            #two_procent = counts[1] / len(all_lines) * 100
            return [(counts[0] / len(all_lines) * 100), (counts[1] / len(all_lines) * 100)]



def main():
    '''Сборка'''
    if len(sys.argv) != 2:
        print("Нужно писать один аргумент")
        return
    name = sys.argv[1]
    object_classa = Research(name)
    calculator = Research.Calculations()

    try:
        file_reading_text = object_classa.file_reader()
        print(file_reading_text)
        file_count = calculator.count(file_reading_text)
        print(f"{file_count[0]} {file_count[1]}")
        file_procents = calculator.fractions(file_reading_text, file_count)
        print(f"{file_procents[0]} {file_procents[1]}")
    except Exception as e:
        print(f"Ошибка: {e}")
        
if __name__ == "__main__":
    main()


