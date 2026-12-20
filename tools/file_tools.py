def read_file(file_path):

    with open(file_path, "r") as file:
        return file.read()

def write_file(file_path, content):
    with open(file_path, "w") as file:
        file.write(content)
        return "Successfully written into file"


if __name__ == "__main__":
    message = "My first agent file tool!"

    print(write_file("agent_report.txt", message))

    content = read_file("agent_report.txt")
    print(content)