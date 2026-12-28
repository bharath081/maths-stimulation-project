
import sympy as sp

# Define the variables
x, y = sp.symbols('x y')

# Define the function
f = x**2 + 3*x*y + y**2

print("Given function:")
print("f(x,y) =", f)

# Partial differentiation with respect to x
df_dx = sp.diff(f, x)

# Partial differentiation with respect to y
df_dy = sp.diff(f, y)

print("\nPartial derivative with respect to x:")
print("df/dx =", df_dx)

print("\nPartial derivative with respect to y:")
print("df/dy =", df_dy)

# Calculate at x = 2, y = 3
value_x = df_dx.subs({x: 2, y: 3})
value_y = df_dy.subs({x: 2, y: 3})

print("\nAt x = 2 and y = 3:")
print("df/dx =", value_x)
print("df/dy =", value_y)
