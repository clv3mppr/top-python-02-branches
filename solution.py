def total(a,b,c,operation):
    if operation=='sum': return a+b+c
    if operation=='product': return a*b*c
    raise ValueError('Выбор: sum или product')

def select_value(a,b,c,operation):
    if operation=='max': return max(a,b,c)
    if operation=='min': return min(a,b,c)
    if operation=='mean': return (a+b+c)/3
    raise ValueError('Выбор: max, min или mean')

def convert_meters(m,unit):
    if m < 0: raise ValueError('Длина не может быть отрицательной')
    if unit=='miles': return m/1609.344
    if unit=='inches': return m/0.0254
    if unit=='yards': return m/0.9144
    raise ValueError('Выбор: miles, inches или yards')

def run(task):
    if task in (1,2):
        a,b,c=float(input()),float(input()),float(input())
        result=(total if task==1 else select_value)(a,b,c,input().strip())
    elif task==3: result=convert_meters(float(input()),input().strip())
    else: raise ValueError('Номер задания 1..3')
    print(f'{result:.10g}')

if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser(description='Номер задания задаётся аргументом командной строки')
    parser.add_argument('task',type=int)
    args=parser.parse_args()
    try:
        run(args.task)
    except (ValueError, EOFError) as error:
        parser.exit(2, 'Ошибка ввода: '+str(error)+'\n')
