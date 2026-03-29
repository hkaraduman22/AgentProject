# Mystery Module

`mystery_module.py` contains a function `fn_x` that calculates the roots of a quadratic equation using the quadratic formula.

## Function: `fn_x(a, b, c)`

### Description:
This function calculates the real roots of a quadratic equation in the form `ax^2 + bx + c = 0`. It uses the discriminant (`d = b^2 - 4ac`) to determine the nature of the roots:
*   If `d < 0`, there are no real roots, and the function returns `None`.
*   If `d >= 0`, there are one or two real roots, which are calculated using the quadratic formula: `(-b ± √d) / (2a)`.

### Inputs:
*   `a` (float or int): The coefficient of the x^2 term.
*   `b` (float or int): The coefficient of the x term.
*   `c` (float or int): The constant term.

### How to Run:
To use this module, you can import it into another Python script and call the `fn_x` function with appropriate numerical inputs. 

**Example:**

```python
import mystery_module

# Example 1: Two distinct real roots
roots1 = mystery_module.fn_x(1, -3, 2)  # x^2 - 3x + 2 = 0  => roots are 1 and 2
print(f"Roots for (1, -3, 2): {roots1}")

# Example 2: One real root (or two identical real roots)
roots2 = mystery_module.fn_x(1, -4, 4)  # x^2 - 4x + 4 = 0  => root is 2
print(f"Roots for (1, -4, 4): {roots2}")

# Example 3: No real roots
roots3 = mystery_module.fn_x(1, 1, 1)   # x^2 + x + 1 = 0  => no real roots
print(f"Roots for (1, 1, 1): {roots3}")