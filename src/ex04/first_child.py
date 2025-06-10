#!/usr/bin/env python3
import sys
from random import randint

#--------------------------------------------------------------------------------------------------

class Research:
    
    def __init__(self, name_path):
        self.name_path = name_path

    def file_reader(self) -> list:
        #Отлавливает ошибки, считывает файл, возвращает список списков нулей и единиц
        has_hadder = True
        
        try:        
            with open(self.name_path, "r", encoding="utf-8") as file:
                all_lines = file.readlines()
        except FileNotFoundError:
            raise Exception(f"Файл {self.name_path} не найден")
        except PermissionError:
            raise Exception(f"Нет доступа к фалй {self.name_path}")

        if len(all_lines) < 1:
            raise Exception("пустой файл")
        
        header = all_lines[0].strip().split(',')
        if len(header) !=2 or header != ['head','tail']:
            has_hadder = False 
        
        for i in all_lines[1:]:
            body = i.strip().split(',')
            if len(body) != 2 or body not in [['0','1'],['1','0']]:
                raise Exception("Тело файла не соответствует стандарту")

        if has_hadder == True:
            return [list(map(int, i.strip().split(","))) for i in all_lines[1:]]
        else:
            return [list(map(int, i.strip().split(","))) for i in all_lines]

#-----------------------------------------------------------------------------------------------
    
    class Calculations:
        #Рассчитывает количество и процентовку
        def __init__(self, file_reading_text):
            self.file_reading_text = file_reading_text
        
        def count(self) -> list:
            return [sum([i[0] for i in self.file_reading_text]), sum([i[1] for i in self.file_reading_text])]
        
        def fractions(self, counts:list) -> list:
            #one_procent = counts[0] / len(all_lines) * 100
            #two_procent = counts[1] / len(all_lines) * 100
            return [(counts[0] / len(self.file_reading_text) * 100), (counts[1] / len(self.file_reading_text) * 100)]

#-------------------------------------------------------------------------------------------------
        
class Analytics(Research.Calculations):
    #Дочерний класс калькултора
    def __init__(self, file_reading_text):
        super().__init__(file_reading_text)
    #Подбрасываем монетку
    def predict_random(self, number:int) -> list[list]:
        result = []
        for _ in range(number):
            check = randint(0,1)
            check_two = 0
            if check == 0:
                check_two = 1
            result.append([check, check_two])
        return result                
    '''Возвращаем последний элемент'''    
    def predict_last(self):
        return self.file_reading_text[-1]
        
#-----------------------------------------------------------------------------------------------------

def main():
    if len(sys.argv) != 2:
        print("Нужно писать один аргумент")
        return
    name = sys.argv[1]
    
    try:
#-----------------------------------------------------------------------------------------------------
        object_classa = Research(name)
        file_reading_text = object_classa.file_reader()
        print(file_reading_text)
#-----------------------------------------------------------------------------------------------------  
        calculator = Research.Calculations(file_reading_text)      
        file_count = calculator.count()
        print(f"{file_count[0]} {file_count[1]}")
   
        file_procents = calculator.fractions(file_count)
        print(f"{file_procents[0]} {file_procents[1]}")
        
#-----------------------------------------------------------------------------------------------------
        analitics = Analytics(file_reading_text)
        randome = analitics.predict_random(3)
        print(randome)
        
        last = analitics.predict_last()
        print(last)

#-----------------------------------------------------------------------------------------------------
        
    except Exception as e:
        print(f"Ошибка: {e}")
        
if __name__ == "__main__":
    main()


