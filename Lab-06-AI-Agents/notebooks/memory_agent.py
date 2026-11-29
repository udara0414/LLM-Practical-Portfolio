
import ast
import operator
import sqlite3
from datetime import datetime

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
# 2. SQLite Database Setup
# =====================================

DATABASE_NAME = "agent_memory.db"


def initialize_database():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            information TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# =====================================
# 3. Save Memory
# =====================================

def save_memory(information):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO memories (information, created_at)
        VALUES (?, ?)
        """,
        (information, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )

    connection.commit()
    connection.close()


# =====================================
# 4. Calculator Tool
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
# 5. Memory Search Tool
# =====================================

@tool
def memory_search(keyword: str) -> str:
    """Retrieve previously stored user information from SQLite."""

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT information
        FROM memories
        WHERE information LIKE ?
        ORDER BY id DESC
        LIMIT 10
        """,
        (f"%{keyword}%",)
    )

    results = cursor.fetchall()

    connection.close()

    if results:

        return "\n".join(
            [item[0] for item in results]
        )

    return "No matching memories found."


# =====================================
# 6. Initialize Database
# =====================================

initialize_database()


# =====================================
# 7. Agent Execution Loop
# =====================================

print("================================")
print("         MEMORY AI AGENT")
print("================================")

print("Available Tools:")
print("1. Calculator")
print("2. Memory Search")

print("Type 'exit' to stop.")


while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":

        print("Agent stopped.")

        break

    if not user_input:
        continue

    try:

        # ---------------------------------
        # Save user information
        # ---------------------------------

        name_match = None

        import re

        name_match = re.search(
            r"my name is\s+([A-Za-z][A-Za-z\s'-]*)",
            user_input,
            re.IGNORECASE
        )

        if name_match:

            name = name_match.group(1).strip()

            save_memory(f"User's name is {name}.")

            print(f"\nAgent: Nice to meet you, {name}!")

            continue

        # ---------------------------------
        # Memory Search
        # ---------------------------------

        if any(word in user_input.lower() for word in [
            "my name",
            "remember",
            "what do you know about me"
        ]):

            keyword = "name" if "name" in user_input.lower() else user_input

            result = memory_search.invoke({
                "keyword": keyword
            })

            print("\nTool Called: memory_search")

            if "No matching memories found" not in result:

                print("Agent:", result)

            else:

                print("Agent: I don't have that information in my memory.")

            continue

        # ---------------------------------
        # Calculator
        # ---------------------------------

        response = llm.invoke(
            "You are a calculator assistant. "
            "Return a calculator request in this exact format: "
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

            result = calculator.invoke({
                "expression": expression
            })

            print("Calculator Result:", result)

            print("Agent:", f"The answer is {result}.")

        else:

            print("\nAgent:", output)

    except Exception as error:

        print("\nError:", error)
