import turtle


def creating_l_system(iterations, axiom, rules) -> str:
    start_string = axiom
    if iterations == 0:
        return axiom
    for _ in range(iterations):
        start_string = axiom.replace('F', rules['F'])
        axiom = start_string
    end_string = axiom
    return end_string


def drawing_l_system(t, instructions, angle, distance):
    count = 0
    # turtle.tracer(100)
    for command in instructions:
        if command == 'F':
            t.forward(distance)
            count += 1
        elif command == '+':
            t.right(angle)
        elif command == '-':
            t.left(angle)
        if count % 2 == 0:
            t.color('#4ba8eb')
        elif count % 3 == 0:
            t.color('#0cbbf0')
        elif count % 5 == 0:
            t.color('#42c9db')


def main(iterations, axiom, rules, angle, pensize, distance, choice):
    instructions = creating_l_system(iterations, axiom, rules)

    t = turtle.Turtle(visible=False)
    window = turtle.Screen()
    window.setup(1920, 1080, 0, 0)

    t.color('#0cbbf0')
    t.speed(0)
    t.pensize(pensize)

    t.penup()
    t.left(180)
    t.fd(500)
    t.rt(180)
    t.pendown()
    t.write(choice, False, 'right', ("Arial", 25, "normal"))
    t.penup()
    t.fd(500)
    t.pendown()

    drawing_l_system(t, instructions, angle, distance)

    window.exitonclick()


choice = input()
print(choice)
if choice == 'Снежинка Коха':
    main(iterations=4,
         axiom='F--F--F',
         rules={"F": "F+F--F+F"},
         angle=60,
         pensize=2,
         distance=5,
         choice=choice)

elif choice == 'Кривая Леви':
    main(iterations=9,
         axiom='F',
         rules={"F": "+F--F+"},
         angle=45,
         pensize=3,
         distance=10,
         choice=choice)
elif choice == 'Плитки':
    main(iterations=3,
         axiom='F+F+F+F',
         rules={'F': 'FF+F-F+F+FF'},
         angle=90,
         pensize=3,
         distance=20,
         choice=choice)
elif choice == 'Кривая Tedragon':
    main(iterations=7,
         axiom='F',
         rules={"F": "F-F+F"},
         angle=120,
         pensize=2,
         distance=8,
         choice=choice)
elif choice == 'Pentaplexity':
    main(iterations=3,
         axiom='F++F++F++F++F',
         rules={"F": "F++F++F+++++F-F++F"},
         angle=36,
         pensize=2,
         distance=10,
         choice=choice)

# 'Снежинка Коха'
# 'Кривая Леви'
# 'Плитки'
# 'Кривая Tedragon'
# 'Pentaplexity'
