def recursion_tree(n):
    original_n = n
    level = 0
    total_cost = 0
    output_lines = []

    print("\nRecursion Tree for T(n) = 2T(n/2) + n^2\n")

    header = f"{'Level':<10}{'Subproblems':<15}{'Subproblem Size':<20}{'Cost at Level':<20}"
    separator = "-" * 70

    print(header)
    print(separator)

    output_lines.append("Recursion Tree for T(n) = 2T(n/2) + n^2\n\n")
    output_lines.append(header + "\n")
    output_lines.append(separator + "\n")

    current_n = n

    while current_n >= 1:
        subproblems = 2 ** level
        subproblem_size = current_n
        cost_per_node = subproblem_size ** 2
        cost_at_level = subproblems * cost_per_node

        total_cost += cost_at_level

        row = f"{level:<10}{subproblems:<15}{subproblem_size:<20}{cost_at_level:<20}"
        print(row)
        output_lines.append(row + "\n")

        current_n = current_n // 2
        level += 1

    print(separator)
    print(f"Total Work T({original_n}) = {total_cost}")

    output_lines.append(separator + "\n")
    output_lines.append(f"Total Work T({original_n}) = {total_cost}\n")

    with open("recursion_tree_output.txt", "w") as file:
        file.writelines(output_lines)

    print("\nOutput successfully saved to recursion_tree_output.txt")

if __name__ == "__main__":
    n = int(input("Enter value of n (power of 2 recommended): "))
    recursion_tree(n)