**Smart Calculator**  
This program is an interactive calculator that evaluates mathematical expressions entered by the user, strictly following operation precedence rules.  

**Key Features:**  
- Supports basic operations: addition `+`, subtraction `-`, multiplication `*`, division `/`, exponentiation `^`, and custom root `@` (where `a@b` means the b-th root of a).  
- Correctly handles nested parentheses using recursion.  
- Parses numbers and operators from the expression, supporting negative numbers at the start or immediately after an operator.  
- Executes calculations in the correct scientific order:  
  1. Parentheses.  
  2. Exponents and roots.  
  3. Multiplication and division (left to right).  
  4. Addition and subtraction (left to right).  
- Includes error checking for division by zero, zero root index, and unclosed parentheses.  
- Displays the result neatly: as an integer if it's a whole number, otherwise rounded to 4 decimal places.  
- Allows exiting the program by typing `exit`, `quit`, or `0`.  

**Usage Example:**  
- Input: `( 2 + 3 ) * 4 ^ 2`  
- Output: `80`  
- Input: `27 @ 3` (cube root of 27)  
- Output: `3.0`
