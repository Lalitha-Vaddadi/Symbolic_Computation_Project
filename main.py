from env import SymbolicEnv

def main():
    env = SymbolicEnv()

    print("Enter a symbolic expression (use diff(), integrate(), sin(), etc.):")
    expr_str = input()

    if not env.set_expression(expr_str):
        print("Invalid input. Exiting.")
        return

    final_expr = env.simplify_sequence()
    steps = env.show_steps()

    print("\n--- Simplification Steps ---")
    for step in steps:
        print(step)

    print("\n✅ Final Expression:")
    print(final_expr)

if __name__ == "__main__":
    main()
