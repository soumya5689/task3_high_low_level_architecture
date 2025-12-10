# tests/test_cli.py

from architecture.pipeline import generate_architecture

if __name__ == "__main__":
    print("\n=== Architecture Generator CLI ===\n")

    req = input("Enter high-level requirement: ")

    result = generate_architecture(req)

    print("\n--- MODULES ---")
    for m in result["modules"]:
        print("•", m)

    print("\n--- LOW LEVEL DESIGN ---")
    print(result["architecture"])
