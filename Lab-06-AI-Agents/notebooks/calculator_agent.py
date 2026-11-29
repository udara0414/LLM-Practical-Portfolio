
import ast
import operator
import re
import subprocess
import os
import platform
import psutil

from datetime import datetime
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain.tools import tool


# =====================================
# 1. Initialize LLM
# =====================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# =====================================
# 2. Calculator Tool
# =====================================

@tool
def calculator(expression: str) -> str:
    """Perform mathematical calculations."""

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def evaluate(node):

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](
                evaluate(node.operand)
            )

        raise ValueError("Invalid mathematical expression")

    try:
        tree = ast.parse(expression, mode="eval")
        return str(evaluate(tree.body))

    except Exception as error:
        return f"Calculation error: {error}"


# =====================================
# 3. Date and Time Tool
# =====================================

@tool
def get_current_datetime() -> str:
    """Get the current date and time."""

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# =====================================
# 4. Notepad Tool
# =====================================

@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad and write user-provided text."""

    try:
        subprocess.Popen(
            ["notepad.exe"],
            stdin=subprocess.PIPE
        )

        import pyautogui
        import time

        time.sleep(2)
        pyautogui.write(text, interval=0.03)

        return "Notepad opened and text written successfully."

    except Exception as error:
        return f"Notepad error: {error}"


# =====================================
# 5. File Search Tool
# =====================================

@tool
def search_files(directory: str, keyword: str) -> str:
    """Search for files by name or extension in a directory."""

    try:
        folder = Path(directory)

        if not folder.exists() or not folder.is_dir():
            return "Directory does not exist."

        results = [
            str(file)
            for file in folder.rglob("*")
            if file.is_file()
            and (
                keyword.lower() in file.name.lower()
                or file.suffix.lower() == keyword.lower()
            )
        ]

        if results:
            return "\n".join(results[:50])

        return "No matching files found."

    except Exception as error:
        return f"File search error: {error}"


# =====================================
# 6. File Creation Tool
# =====================================

@tool
def create_text_file(filename: str, content: str) -> str:
    """Create a text file with user-provided content."""

    try:
        file_path = Path(filename)

        if file_path.suffix.lower() != ".txt":
            file_path = file_path.with_suffix(".txt")

        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")

        return f"File created successfully: {file_path.resolve()}"

    except Exception as error:
        return f"File creation error: {error}"


# =====================================
# 7. System Information Tool
# =====================================

@tool
def get_system_information() -> str:
    """Get operating system, processor and memory information."""

    try:
        memory = psutil.virtual_memory()

        information = (
            f"Operating System: {platform.system()} "
            f"{platform.release()}\n"
            f"Processor: {platform.processor()}\n"
            f"Total Memory: {round(memory.total / (1024**3), 2)} GB\n"
            f"Available Memory: {round(memory.available / (1024**3), 2)} GB"
        )

        return information

    except Exception as error:
        return f"System information error: {error}"


# =====================================
# 8. Agent Execution Loop
# =====================================

print("================================")
print("       CALCULATOR AI AGENT")
print("================================")
print("Available tools:")
print("Calculator")
print("Date and Time")
print("Notepad")
print("File Search")
print("File Creation")
print("System Information")
print("Type 'exit' to stop.")


while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("Agent stopped.")
        break

    if not user_input:
        continue

    try:

        command = user_input.lower()

        # Notepad Tool
        if "notepad" in command:

            text = input("Enter text for Notepad: ")

            result = open_notepad.invoke({
                "text": text
            })

            print("\nTool Called: open_notepad")
            print("Agent:", result)

        # Date and Time Tool
        elif "date" in command or "time" in command:

            result = get_current_datetime.invoke({})

            print("\nTool Called: get_current_datetime")
            print("Agent:", result)

        # File Search Tool
        elif "search file" in command or "find file" in command:

            directory = input("Enter directory path: ")
            keyword = input("Enter filename or extension: ")

            result = search_files.invoke({
                "directory": directory,
                "keyword": keyword
            })

            print("\nTool Called: search_files")
            print("Agent:", result)

        # File Creation Tool
        elif "create file" in command:

            filename = input("Enter file name: ")
            content = input("Enter file content: ")

            result = create_text_file.invoke({
                "filename": filename,
                "content": content
            })

            print("\nTool Called: create_text_file")
            print("Agent:", result)

        # System Information Tool
        elif "system information" in command or "system info" in command:

            result = get_system_information.invoke({})

            print("\nTool Called: get_system_information")
            print("Agent:", result)

        # Calculator Tool
        else:

            response = llm.invoke(
                "You are a calculator assistant. "
                "Return a calculator tool request in this format: "
                '{"name": "calculator", "parameters": '
                '{"expression": "25 * 4"}}. '
                "Do not calculate the answer yourself. "
                f"User question: {user_input}"
            )

            output = response.content

            match = re.search(
                r'"expression"\s*:\s*"([^"]+)"',
                output
            )

            if match:

                expression = match.group(1)

                print("\nTool Called: calculator")
                print("Expression:", expression)

                result = calculator.invoke({
                    "expression": expression
                })

                print("Calculator Result:", result)
                print("\nAgent:", f"The answer is {result}.")

            else:
                print("\nAgent:", output)

    except Exception as error:
        print("\nError:", error)
