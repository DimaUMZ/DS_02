#!/usr/bin/env python3
class Must_read:
    
    with open("data.csv", "r", encoding="utf-8") as f:
        print('\n'.join([i.strip() for i in f.readlines()]))
            
    
if __name__ == '__main__':
    try:
        Must_read()
    except FileNotFoundError:
        print(f"файл data.csv не найден")
    except Exception as e:
        print(f'Ошибка: {e}')
