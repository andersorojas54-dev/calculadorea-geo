pi = 3.1416

print("\n**CALCULADORA GEOMETRICA**\n")

figuras = 0

while figuras != 10:

    figuras = int(input("- Escoge la figura a calcular:\n\n1.Rectangulo \n2.Circulo \n3.Triangulo \n4.Trapecio \n5.Cubo \n6.Esfera \n7.Cilindro \n8.Prisma \n9.Triangulo rectangulo \n10.Salir \n-> "))

    if figuras == 1:

        rectangulo = int(input("Que vas a calcular?\n1.area \n2.base \n3.altura\n-> "))

        if rectangulo == 1:
            B = int(input("base: "))
            A = int(input("altura: "))
            if B < 0 or A < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area:", B * A)

        elif rectangulo == 2:
            area = int(input("Area: "))
            altura = int(input("Altura: "))
            if area < 0 or altura < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Base:", area / altura)

        elif rectangulo == 3:
            area = int(input("Area: "))
            base = int(input("Base: "))
            if area < 0 or base < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Altura:", area / base)

    elif figuras == 2:

        circulo = int(input("1.Area \n2.Circunferencia\n3.Diametro \n4.Radio \n-> "))

        if circulo == 1:
            r = int(input("Radio: "))
            if r < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area:", pi * r**2)

        elif circulo == 2:
            r = int(input("Radio: "))
            if r < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Circunferencia:", 2 * pi * r)

        elif circulo == 3:
            r = int(input("Radio: "))
            if r < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Diametro:", 2 * r)

        elif circulo == 4:
            d = int(input("Diametro: "))
            if d < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Radio:", d / 2)

    elif figuras == 3:

        triangulo = int(input('1.Area \n2.Base \n3.Altura \n-> '))

        if triangulo == 1:
            b = int(input("base: "))
            h = int(input("altura: "))
            if b < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area:", (b*h)/2)

        elif triangulo == 2:
            area = int(input("area: "))
            h = int(input("altura: "))
            if area < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Base:", (2*area)/h)

        elif triangulo == 3:
            area = int(input("area: "))
            b = int(input("base: "))
            if area < 0 or b < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Altura:", (2*area)/b)

    elif figuras == 4:

        trapecio = int(input('1.Base menor \n2.Base mayor \n3.Altura \n4.Area \n-> '))

        if trapecio == 4:
            b = int(input('Base menor: '))
            B = int(input('Base mayor: '))
            h = int(input('Altura: '))
            if b < 0 or B < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area:", ((B+b)*h)/2)

        elif trapecio == 3:
            b = int(input('Base menor: '))
            B = int(input('Base mayor: '))
            area = int(input('Area: '))
            if b < 0 or B < 0 or area < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Altura:", (2*area)/(B+b))

        elif trapecio == 2:
            b = int(input('Base menor: '))
            area = int(input('Area: '))
            h = int(input('Altura: '))
            if b < 0 or area < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Base mayor:", ((2*area)/h)-b)

        elif trapecio == 1:
            area = int(input('Area: '))
            h = int(input('Altura: '))
            B = int(input('Base mayor: '))
            if area < 0 or h < 0 or B < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Base menor:", ((2*area)/h)-B)

    elif figuras == 5:

        cubo = int(input('1.Volumen \n2.Area total \n3.Diagonal \n->'))

        if cubo == 1:
            l = int(input('lado: '))
            if l < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Volumen:", l**3)

        elif cubo == 2:
            l = int(input('lado: '))
            if l < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area:", 6*l**2)

        elif cubo == 3:
            l = int(input('lado: '))
            if l < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Diagonal:", l*1.732)

    elif figuras == 6:

        esfera = int(input('1.Volumen \n2.Area \n->'))

        if esfera == 1:
            r = int(input("Radio: "))
            if r < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Volumen:", ((4*pi)/3)*r**3)

        elif esfera == 2:
            r = int(input("Radio: "))
            if r < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area:", 4*pi*r**2)

    elif figuras == 7:

        cilindro = int(input('1.Volumen \n2.Area total \n3.Area lateral \n-> '))

        if cilindro == 1:
            r = int(input("Radio: "))
            h = int(input("Altura: "))
            if r < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Volumen:", pi*r**2*h)

        elif cilindro == 2:
            r = int(input("Radio: "))
            h = int(input("Altura: "))
            if r < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area total:", 2*pi*r*(r+h))

        elif cilindro == 3:
            r = int(input("Radio: "))
            h = int(input("Altura: "))
            if r < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area lateral:", 2*pi*r*h)

    elif figuras == 8:

        prisma = int(input('1.Volumen \n2.Lateral \n3.Area total \n-> '))

        if prisma == 1:
            A = int(input("Area base: "))
            h = int(input("Altura: "))
            if A < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Volumen:", A*h)

        elif prisma == 2:
            P = int(input("Perimetro: "))
            h = int(input("Altura: "))
            if P < 0 or h < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Lateral:", P*h)

        elif prisma == 3:
            Al = int(input("Area lateral: "))
            Ab = int(input("Area base: "))
            if Al < 0 or Ab < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Area total:", Al + 2*Ab)

    elif figuras == 9:

        tr = int(input('1.Hipotenusa \n2.Cateto \n-> '))

        if tr == 1:
            a = int(input("Cateto a: "))
            b = int(input("Cateto b: "))
            if a < 0 or b < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Hipotenusa:", (a**2 + b**2)**0.5)

        elif tr == 2:
            c = int(input("Hipotenusa: "))
            b = int(input("Cateto: "))
            if c < 0 or b < 0:
                print("**Error: no se permiten valores negativos**")
                continue
            print("Cateto:", (c**2 - b**2)**0.5)

    elif figuras == 10:
        print("**Vuelve cuando quieras**")

    else:
        print("**valor invalido**")
