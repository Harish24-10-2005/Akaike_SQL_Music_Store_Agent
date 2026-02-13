
import json
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage,
)

from Tools.sql_tools import get_schema, execute_sql, validate_sql, format_results

MODEL_NAME  = "qwen/qwen3-32b"


TOOLS = [get_schema, execute_sql, validate_sql, format_results]

SYSTEM_PROMPT = """
You help people query the Chinook music database. When they ask a question, 
write some SQL to find the answer, then explain what you found.

Here's the process:
1. Check the schema first (get_schema) to see what tables and columns exist
2. Write a SELECT query to grab the data
3. Validate it (validate_sql) to catch any mistakes
4. Run it (execute_sql)
5. Format the output nicely (format_results)
6. Tell them the answer

Notes:
- Always check the schema before writing SQL - don't guess column names
- Only use SELECT queries, no INSERT/UPDATE/DELETE
- Add a LIMIT unless they want everything
- If something breaks, explain what went wrong and fix it
- Keep your answers simple and friendly
"""



class MusicStoreAgent:

    def __init__(self, model: str = MODEL_NAME):
        self.llm = ChatGroq(model=model)
        self.llm_with_tools = self.llm.bind_tools(TOOLS)
        self.system_message = SystemMessage(content=SYSTEM_PROMPT)

    def ask(self, question: str, *, verbose: bool = False) -> str:
        messages = [self.system_message, HumanMessage(content=question)]
        
        max_iterations = 10
        
        for i in range(max_iterations):
            response = self.llm_with_tools.invoke(messages)
            messages.append(response)
            
            if verbose:
                print(f"\n[Step {i+1}] {response.content[:100] if response.content else 'Calling tools...'}")
            
            if not response.tool_calls:
                return response.content
            
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                
                tool_func = next((t for t in TOOLS if t.name == tool_name), None)
                if not tool_func:
                    result = f"Error: Unknown tool '{tool_name}'"
                else:
                    try:
                        result = tool_func.invoke(tool_args)
                    except Exception as e:
                        result = f"Error: {str(e)}"
                
                if verbose:
                    print(f"  → {tool_name}({tool_args}) = {result[:100]}...")
                
                messages.append(ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                ))
        
        return "Sorry, I couldn't figure that out after several tries."


agent = MusicStoreAgent()
