
import ast
import operator
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

from langchain.tools import tool
from langchain_ollama import ChatOllama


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

DATABASE_NAME = Path(__file__).with_name("agent_memory.db")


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


def save_memory(information):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO memories (information, created_at)
        VALUES (?, ?)
        """,
        (
            information,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    connection.commit()
    connection.close()


# =====================================
# 3. Calculator Tool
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
# 4. Memory Search Tool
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
        return "\n".join(item[0] for item in results)

    return "No matching memories found."


# =====================================
# 5. RAG Search Tool
# =====================================

# Connect to Lab 05 RAG project

LAB5_PATH = (
    Path(__file__).resolve().parent.parent
    / "Lab-05-RAG_Project"
)

sys.path.insert(0, str(LAB5_PATH))

from src.chatbot import ask_question


@tool
def rag_search(question: str) -> str:
    """Retrieve relevant information from the NSBM university knowledge base."""

    try:

        answer, sources = ask_question(question)

        source_details = "\n".join(
            f"- {source['file']} - Page {source['page']}"
            for source in sources
        )

        return (
            f"Answer:\n{answer}\n\n"
            f"Sources:\n{source_details}"
        )

    except Exception as error:

        return f"RAG Search Error: {error}"


# =====================================
# 6. Initialize Database
# =====================================

initialize_database()


# =====================================
# 7. Agent Execution Loop
# =====================================

print("================================")
print("          RAG AI AGENT")
print("================================")

print("Available Tools:")
print("1. Calculator")
print("2. Memory Search")
print("3. RAG Search")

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

            keyword = (
                "name"
                if "name" in user_input.lower()
                else user_input
            )

            result = memory_search.invoke({
                "keyword": keyword
            })

            print("\nTool Called: memory_search")
            print("Agent:", result)

            continue

        # ---------------------------------
        # Calculator
        # ---------------------------------

        if any(word in user_input.lower() for word in [
            "calculate",
            "what is",
            "multiply",
            "divide",
            "add",
            "subtract"
        ]) and re.search(r"\d", user_input):

            response = llm.invoke(
                "Extract the mathematical expression from this request. "
                "Return ONLY the expression, without explanation. "
                f"Request: {user_input}"
            )

            expression = response.content.strip()

            expression = expression.replace("`", "")

            print("\nTool Called: calculator")

            result = calculator.invoke({
                "expression": expression
            })

            print("Calculator Result:", result)

            continue

        # ---------------------------------
        # RAG Search
        # ---------------------------------

        print("\nTool Called: rag_search")

        result = rag_search.invoke({
            "question": user_input
        })

        print("\nAgent:", result)

    except Exception as error:

        print("\nError:", error)
