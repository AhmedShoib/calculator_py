def solve_expression(expression):
    # Clean text from spaces
    expression = expression.replace(" ","")

    # 1. Process parentheses (recursion)
    while '(' in expression:
        start = expression.rfind('(')  # Last open parenthesis
        end = expression.find(')', start)  # First closing parenthesis after it

        if end == -1:
            raise ValueError("There is an unclosed open parenthesis!")

        sub_expr = expression[start + 1:end]
        sub_result = solve_expression(sub_expr)

        # Replace parenthesis with the result
        expression = expression[:start] + str(sub_result) + expression[end + 1:]

    # 2. Parse numbers and operators
    numbers, operators = parse_input(expression)
    if not numbers:
        return 0

    # 3. Perform calculation in correct mathematical order
    return calculate(numbers, operators)

def parse_input(expression):
    numbers_list = []
    operators_list = []
    current_num_str = ""
    ops_set = {'+', '-', '*', '/', '^', '@'}

    for i, char in enumerate(expression):
        # Support negative numbers (at the beginning or after an operator)
        if char == '-' and (i == 0 or expression[i-1] in ops_set):
            current_num_str += char
        elif char.isdigit() or char == '.':
            current_num_str += char
        elif char in ops_set:
            if current_num_str:
                numbers_list.append(float(current_num_str))
                operators_list.append(char)
                current_num_str = ""
            else:
                raise ValueError(f"Error in operator position: {char}")

    if current_num_str:
        numbers_list.append(float(current_num_str))

    return numbers_list, operators_list

def calculate(nums, ops):
    numbers = nums[:]
    operators = ops[:]

    # Stage 1: Exponents and roots (highest priority after parentheses)
    i = 0
    while i < len(operators):
        if operators[i] in {'^', '@'}:
            n1 = numbers[i]
            n2 = numbers[i+1]
            if operators[i] == '^':
                res = n1 ** n2
            else:  # Custom root operation
                if n2 == 0:
                    raise ValueError("Root index cannot be zero!")
                res = n1 ** (1/n2)

            numbers[i] = res
            numbers.pop(i+1)
            operators.pop(i)
        else:
            i += 1

    # Stage 2: Multiplication and division
    i = 0
    while i < len(operators):
        if operators[i] in {'*', '/'}:
            n1 = numbers[i]
            n2 = numbers[i+1]
            if operators[i] == '/':
                if n2 == 0:
                    raise ValueError("Cannot divide by zero!")
                res = n1 / n2
            else:
                res = n1 * n2

            numbers[i] = res
            numbers.pop(i+1)
            operators.pop(i)
        else:
            i += 1

    # Stage 3: Addition and subtraction
    result = numbers[0]
    for i in range(len(operators)):
        if operators[i] == '+':
            result += numbers[i+1]
        elif operators[i] == '-':
            result -= numbers[i+1]

    return result

# --- Interactive program ---
print("="*13)
print("Smart Calculator")
print("="*13)

while True:
    user_input = input("\nEnter equation (or 'exit'): ").strip()

    if user_input.lower() in ["exit", "quit", "0"]:
        print("="*17)
        print("Thank you for using the calculator!")
        break

    if not user_input:
        continue

    try:
        final_result = solve_expression(user_input)
        # Format result to remove extra decimals if the number is an integer
        if isinstance(final_result, float) and final_result.is_integer():
            print(f"Result: {int(final_result)}")
        else:
            print(f"Result: {round(final_result, 4)}")  # Round to 4 decimal places
    except Exception as e:
        print(f"⚠️ Error: {e}")
