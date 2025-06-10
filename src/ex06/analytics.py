from random import randint
import os
import requests
import logging

#--------------------------------------------------------------------------------------------------

class Research:
    
    def __init__(self, name_path):             
        self.name_path = name_path
        logging.info(f"УСПЕХ! создали экземпляр класса Ресерч {name_path}")

    def file_reader(self) -> list:
              
        #Отлавливает ошибки, считывает файл, возвращает список списков нулей и единиц
        logging.info(f"УСПЕХ! Начали считывать файл")
        has_hadder = True
        try:        
            with open(self.name_path, "r", encoding="utf-8") as file:
                all_lines = file.readlines()
                logging.info(f'УСПЕХ! файл успешно прочитан')
        except FileNotFoundError:
            logging.error(f'ФЭИЛ! не нашел файл для считывания')
            raise Exception(f"ФЭИЛ! Файл {self.name_path} не найден")
        except PermissionError:
            logging.error(f"ФЭИЛ! нет доступа к файлу")
            raise Exception(f"ФЭИЛ! Нет доступа к фалй {self.name_path}")

        if len(all_lines) < 1:
            logging.error(f"ФЭИЛ! пустой файл")
            raise Exception("ФЭИЛ! пустой файл")
        
        header = all_lines[0].strip().split(',')
        if len(header) !=2 or header != ['head','tail']:
            has_hadder = False 
            logging.info(f'УСПЕХ! проверили на присутствие хедера')
        
        for i in all_lines[1:]:
            body = i.strip().split(',')
            if len(body) != 2 or body not in [['0','1'],['1','0']]:
                logging.error(f"ФЭИЛ! Тело файла не соответствует стандарту")
                raise Exception("ФЭИЛ! Тело файла не соответствует стандарту")

        if has_hadder == True:
            logging.info(f'УСПЕХ! отправили данные !!без хедера!!')
            return [list(map(int, i.strip().split(","))) for i in all_lines[1:]]
        else:
            logging.info(f'УСПЕХ! отправили данные !!с хедером!!')
            return [list(map(int, i.strip().split(","))) for i in all_lines]
        
    # Отправка сообщения в телеграмм
    def telega(self, success: bool): 
        from config import TOKEN, MY_ID       # Ошибка из за циклического импорта, ниипу как исправить...
        webhook_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        
        if not TOKEN or not MY_ID:
            logging.error("ФЭИЛ! Токен или chat_id для Telegram не заданы")
            return
                
        message = "The report has been successfully created" if success else "The report hasn't been created due to an error"
        
        try:
            params = {
                'chat_id': MY_ID,
                'text': message
            }
            response = requests.post(webhook_url, params=params)
            logging.info(f"УСПЕХ! Отправили сообщение в телегу: {message}. статус: {response.status_code}")
        except Exception as e:
            logging.error(f"ФЭИЛ! Ошибка отправки сообщения: {str(e)}")

#-----------------------------------------------------------------------------------------------
    
    class Calculations:
        #Рассчитывает количество и процентовку
        def __init__(self, file_reading_text):
            self.file_reading_text = file_reading_text
            logging.info(f'УСПЕХ! создали обьект класса Калькултор {file_reading_text}')
        
        def count(self) -> list:
            logging.info(f"УСПЕХ! Произвели подсчет орла и решки")
            return [sum([i[0] for i in self.file_reading_text]), sum([i[1] for i in self.file_reading_text])]
        
        def fractions(self, counts:list) -> list:
            #one_procent = counts[0] / len(all_lines) * 100
            #two_procent = counts[1] / len(all_lines) * 100
            logging.info(f"УСПЕХ! произвели расчет процентов")
            return [(counts[0] / len(self.file_reading_text) * 100), (counts[1] / len(self.file_reading_text) * 100)]

#-------------------------------------------------------------------------------------------------
        
class Analytics(Research.Calculations):
    #Дочерний класс калькултора
    def __init__(self, file_reading_text):
        super().__init__(file_reading_text)
        logging.info(f'УСПЕХ! Методы в наследуемый файл переданы')
    #Подбрасываем монетку
    def predict_random(self, number:int) -> list[list]:
        logging.info(f'УСПЕХ! Начинаем генерацию рандомных бросков')
        result = []
        for _ in range(number):
            check = randint(0,1)
            check_two = 0
            if check == 0:
                check_two = 1
            result.append([check, check_two])
        logging.info(f'УСПЕХ! возвращаем полученые 3 броска рандомных такого формата {result}')
        return result                
    #Возвращаем последний элемент
    def predict_last(self):
        logging.info(f"УСПЕХ! возвращаем последний бросок")
        return self.file_reading_text[-1]        
    
    #Запись в файл который сами создаем    
    def save_file_txt(self, data, name:str, formats:str) -> None:
        #gen = next(Research.Analytics.generator())  
        logging.info(f"УСПЕХ! Начинаем запись в файл")   
        try:
            adres_file = os.path.join("Reports",f"{name}.{formats}") #заменил гену на рандинт -_-
            os.makedirs("Reports", exist_ok=True) 
            with open(adres_file, "w", encoding="utf-8") as f: 
                f.write(str(data))
                logging.info(f"УСПЕХ! записали файл в файл и добавили цифры") 
        except Exception as e:
                logging.error(f"ФЭИЛ! Ошибка при записи в файл: {str(e)}")
                raise

         
#-----------------------------------------------------------------------------------------------------
    #@staticmethod
    # def generator():
    #    for i in range(1,100):
        #       yield i
        # создавала только файл_1.тхт а дальше идти не хотела, ну и ладно

        



