try:
    with open("notes.txt", "w", encoding="utf-8") as file:
        file.write("I practiced Python today.\n")
        file.write("I have an exam tomorrow.\n")
        file.write("Review the files chapter.\n")

    with open("notes.txt", "r", encoding="utf-8") as file:
        number = 1
        line = file.readline()
        while line:
            print(f"{number}: {line.strip()}")
            number += 1
            line = file.readline()

except FileNotFoundError:
    print("Error: file not found.")
except PermissionError:
    print("Error: you don't have permission to access the file.")
except OSError as error:
    print(f"File error: {error}")
