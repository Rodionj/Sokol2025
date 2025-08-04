from utils import *

def main():
    while input('Чтобы выйти введи q, а чтобы продольжить ENTER: ') != "q":
        a = int(input('Введи число 1: '))
        b = int(input('Введи число 2: '))
        c = input('Введи знак оператора +, -, *, /, ^: ')

        if c == '+':
            print(summ(a, b))
        elif c == '-':
            print(sub(a, b))
        elif c == '*':
            print(mult(a, b))
        elif c == '/':
            print(aaa(a, b))
        elif c == '^':
            print(poov(a, b))
        else:
            print('Введени неправельный знак')


if __name__ == '__main__':
    main()