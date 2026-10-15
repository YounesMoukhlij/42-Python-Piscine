import sys

if len(sys.argv) == 1:
    exit()
if (len(sys.argv) > 2):
    print("AssertionError: more than one argument is provided")
    exit()

for i in sys.argv[1]:
    if i == '-':
        if i == '-' and len(sys.argv[1]) == 1:
            print("AssertionError: argument is not an integer")
            exit()
        continue
    elif i.isdigit() is False:
        print("AssertionError: argument is not an integer")
        exit()

n = int(sys.argv[1])

if n % 2 == 0:
    print("I'm Even.")
elif n % 2 != 0:
    print("I'm Odd.")



