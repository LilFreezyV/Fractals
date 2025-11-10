import turtle


def creating_l_system(iterations, axiom, rules) -> str:
    start_string = axiom
    if iterations == 0:
        return axiom
    end_string = ""
    for _ in range(iterations):
        end_string = "".join(rules[i] if i in rules else i for i in start_string)
        start_string = end_string

    return end_string


def drawing_l_system(t, instructions, angle, distance):
    count = 0
    turtle.tracer(100)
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


def main(iterations, axiom, rules, angle, pensize, distance, choice, y_offset=0,
         x_offset=0, offset_angle=0):
    instructions = creating_l_system(iterations, axiom, rules)

    t = turtle.Turtle(visible=False)
    window = turtle.Screen()
    window.setup(1920, 1080, 0, 0)

    t.color('#0cbbf0')
    t.speed(0)
    t.pensize(pensize)

    t.penup()
    t.left(150)
    t.fd(500)
    t.rt(180)
    t.pendown()
    t.write(choice, False, 'right', ("Arial", 25, "normal"))
    t.penup()
    t.fd(500)
    t.pendown()

    t.up()
    t.backward(-x_offset)
    t.left(90)
    t.backward(-y_offset)
    t.left(offset_angle)
    t.down()
    t.speed(0)
    drawing_l_system(t, instructions, angle, distance)
    t.hideturtle()

    window.exitonclick()


choice = input()
print(choice)
if choice == 'Снежинка Коха':
    main(iterations=7,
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
elif choice == 'Ковёр Серпинского':
    main(axiom="YF",
         rules={"X": "YF+XF+Y", "Y": "XF-YF-X"},
         iterations=6,  # TOP: 10
         angle=60,
         pensize=2,
         distance=10,
         choice=choice,
         y_offset=-220)
# 'Снежинка Коха'
# 'Кривая Леви'
# 'Плитки'
# 'Кривая Tedragon'
# 'Pentaplexity'
