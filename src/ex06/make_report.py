#!/usr/bin/env python3
from analytics import *
from config import *


#if len(argv) != 2:
#    print("Нужно писать один аргумент")
#    exit()
#name = argv[1]
#name = 'data.csv'
def main():
    try:
#-----------------------------------------------------------------------------------------------------

        #выводит сам текст файла
        object_classa = Research(name)
        file_reading_text = object_classa.file_reader()
        #print(file_reading_text)
        
#-----------------------------------------------------------------------------------------------------  

        #выводит сумму орла и решек (или решки и орла, хрен пойми)
        calculator = Research.Calculations(file_reading_text)      
        file_count = calculator.count()
        #print(f"{file_count[0]} {file_count[1]}")
        
        #процентовка орла и решки
        file_procents = calculator.fractions(file_count)
        #print(f"{file_procents[0]} {file_procents[1]}")
        
#-----------------------------------------------------------------------------------------------------

        #три рандомных броска
        analitics = Analytics(file_reading_text)
        randome = analitics.predict_random(NUM_OF_STEPS)
        #print(randome)
        random_heads = sum([i[0] for i in randome])
        random_tail = sum([i[1] for i in randome])
        
#------------------------------------------------------------------------------------------------------
        
        last = analitics.predict_last()
        #print(last)
        
        report = report_config.format(
            all_line_number_file_reading_text = len(file_reading_text),
            file_count_0 = file_count[0],
            file_count_1 = file_count[1],
            file_procent_0 = file_procents[0],
            file_procent_1 = file_procents[1],
            num_steps = NUM_OF_STEPS,
            random_heads = random_heads,
            random_tail = random_tail,
        )
        
#-----------------------------------------------------------------------------------------------------

        analitics.save_file_txt(report, name_file_write, format_file)
        object_classa.telega(True)
        
    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
        object_classa.telega(False)
        print(f"Error: {e}")
        
if __name__ == "__main__":
    main()