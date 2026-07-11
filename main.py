import matplotlib.pyplot as graph
import numpy as np

def get_function():
    equation = input(
        "Enter a function in terms of x (e.g. x**2 + 2*x, sin(x), log(x), sqrt(x)): "
    )
    return equation

def get_minmax():
    try:
        xmin = float(input("Minimum x value: "))
        xmax = float(input("Maximum x value: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return None
    try:
        ymin = float(input("Minimum y value: "))
        ymax = float(input("Maximum y value: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return None
    return xmin, xmax, ymin, ymax

def get_color():
    color = input("Graph color(green,blue,red...): ")
    return color

def calculate_y(equation,evaluation_context):
    try:
        y = eval(equation, evaluation_context)
    except Exception:
        print("Invalid function. Please enter a valid mathematical function.")
        return None
    return y

def draw_graph(x, y,xmin,xmax,ymin,ymax, color, equation):
    graph.xticks(np.arange(xmin, xmax + 1, 1))
    graph.yticks(np.arange(np.nanmin(y), np.nanmax(y) + 1, 1))
    graph.xlim(xmin, xmax)
    graph.ylim(ymin, ymax)
    graph.grid(True, which="both")
    graph.gca().set_aspect("equal", adjustable="box")
    graph.plot(x, y, color=color, label=equation)
    graph.legend()
    graph.xlabel("x")
    graph.ylabel("y")
    graph.title(f"f(x) = {equation}")
    graph.axhline(0, color="black")
    graph.axvline(0, color="black")
    graph.show()
    graph.close()

while True:
    equation = get_function()
    minmax = get_minmax()
    if minmax is None:
        continue
    xmin, xmax, ymin, ymax = minmax
    if xmin >= xmax:
        print("Minimum x must be smaller than maximum x.")
        continue
    if ymin >= ymax:
        print("Minimum y must be smaller than maximum y.")
        continue
    x = np.linspace(xmin, xmax, 400)
    evaluation_context = {
        "np": np,
        "x": x,
        "sqrt": np.sqrt,
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "log": np.log,
        "log10": np.log10,
        "exp": np.exp,
        "abs": np.abs,
    }
    color= get_color()
    y = calculate_y(equation,evaluation_context)
    if y is None:
        continue
    try:
        draw_graph(x, y, xmin, xmax, ymin, ymax, color, equation)
    except ValueError:
        print("Invalid color.")
        continue
    break
