#!/usr/bin/env python3
class Research:
    
    def file_reader(self):
        with open("data.csv", "r", encoding="utf-8") as f:
            return '\n'.join([i.strip() for i in f.readlines()])
            
    
if __name__ == '__main__':
    try:
        print(Research().file_reader())
    except FileNotFoundError:
        print(f"файл data.csv не найден")
    except Exception as e:
        print(f'Ошибка: {e}')