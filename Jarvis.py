import datetime
import operator

operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv
}

def jarvis(command):
    command = command.lower().strip()

    if command == "hello":
        return "Hello! How can I assist you?"

    elif command == "time":
        return datetime.datetime.now().strftime("%I:%M %p")

    elif command == "date":
        return datetime.date.today().isoformat()

    elif command.startswith("calc "):
        try:
            a, op, b = command[5:].split()
            return str(operations[op](float(a), float(b)))
        except (ValueError, KeyError, ZeroDivisionError):
            return "Invalid calculation."

    elif command == "help":
        return "Commands: hello, time, date, calc, exit"

    return "Command not recognised."

def main():
    print("JARVIS Lite v1.0")
    print("Type help to view commands.")

    while True:
        command = input("You: ")

        if command.lower().strip() == "exit":
            print("JARVIS: Goodbye!")
            break

        print("JARVIS:", jarvis(command))

if __name__ == "__main__":
    main()
