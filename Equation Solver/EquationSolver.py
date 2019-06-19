# Uses Newton's method to solve equation. No imports. Uses Eval for user input.
# Added Recursion to Function.newton_method()

class Function:
    # f = function as requirement to initialize structure.
    def __init__(self, f):
        self.function = f
     
    # x = value to evaluate function at.
    def evaluate(self, x):
        return eval(self.function.replace("x", "(" + x + ")"))

    # x = value to evaluate derivative at.
    def derivative(self, x, dx=0.0001):
        val_x = self.evaluate(x)
        val_dx = self.evaluate(str(float(x) + dx))
        slope = round((val_dx - val_x) / (dx), 5)
        return slope

    # x = x-coordinate value that newton_method begins with.
    def newton_method(self, x):
        ans = float(x) - ((self.evaluate(str(x))) / self.derivative(str(x)))
        if ans == x:
            return ans
        else:
            return self.newton_method(ans)
       
# f         =   function to get roots for.
# xmin      =   minimum range of your roots.
# xmax      =   maximum range of your roots.
# x_step    =   How much each test x-coordinate should increase when testing new root.
def findRoots(f, xmin, xmax, x_step=0.1):
    F = Function(f)
    roots = []
    x = xmin
    while x < xmax:
        x += x_step
        root = F.newton_method(x)
        if root not in roots and root >= xmin and root <= xmax:
            roots.append(root)
    return roots

print(findRoots("x**2-16", -10, 10, x_step=0.01)) # => [-4, 4]
