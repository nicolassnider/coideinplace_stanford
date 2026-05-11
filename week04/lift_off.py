"""
Program: Liftoff
--------------------
Countdown from 10 to 1 and then print Liftoff!
"""
INIT = 10
END = 0
STEP = -1

def main():
    lift_off

def lift_off():
    for i in range(INIT, END, STEP):
        print(i)
    print("Liftoff!")

# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()