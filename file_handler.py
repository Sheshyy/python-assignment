# File Handling and Exception Handling Assignment
# Student learning python :)

def main():
    try:
        # Ask user for filename
        filename = input("Enter the name of the file you want to read: ")

        # Try to open the file for reading
        with open(filename, "r") as f:
            data = f.read()

        # Modify the content (example: make it uppercase)
        modified_data = data.upper()

        # Write modified data into a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified_data)

        print(f"File has been read successfully and modified file saved as '{new_filename}'")

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the filename and try again.")
    except Exception as e:
        print("An unexpected error occurred:", e)


# Run the program
if __name__ == "__main__":
    main()
