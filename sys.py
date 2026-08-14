import sys

def main():
    if len(sys.argv) != 3:
        print("Invalid Number!!")
        return

    n1 = int(sys.argv[1])
    n2 = int(sys.argv[2])

    total = n1 + n2
    print(f"{n1} + {n2} = {total}")


if __name__ == "__main__":
    main()