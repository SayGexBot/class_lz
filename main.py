import Enrique

def main():
    oct=Enrique.octagon(float(input('введите длину стороны октагона: ')))
    print('Радиус описанной окружности: ', oct.opiskar())
    print('Площадь описанной окружности: ', oct.opiskaa())
    print('Радиус вписанной окружности: ', oct.vpiskar())
    print('Площадь вписанной окружности: ', oct.opiskaa())
    print('Площадь восьмиугольника: ', oct.area())
    print('Периметр восьмиугольника: ', oct.perim())
    oct.figuras()

if __name__ == '__main__':
    main()
