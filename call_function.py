from google.genai import types

from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file
from config import WORKING_DIR

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)


def call_function(function_call, verbose=False):
    if verbose:
        print(
            f" - Calling function: {function_call.name}({function_call.args})"
        )
    else:
        print(f" - Calling function: {function_call.name}")

    #Mapping the STRINGS to FUNCTIONS!!
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    function_name = function_call.name
    #If resulting function call is not in our accepted functions
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    args = dict(function_call.args)
    args["working_directory"] = WORKING_DIR
    ## function_map[] returns the desired function, and supply with **args (remember: **args means we are supplying the dict as arguemnts)
    function_result = function_map[function_name](**args) 
    #return the special return type
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )



# def call_function(function_call, verbose=False):
#     print_string = f"Calling function: {function_call.name}"
#     if verbose:
#         print_string += f"({function_call.args})"
#     print(print_string)

#     if function_call.name == "get_files_info":
#         print(get_files_info("calculator", function_call.args["directory"]))
#     elif function_call.name == "get_file_content":
#         print(get_file_content("calculator", function_call.args["file_path"]))
#     elif function_call.name == "write_file":
#         print(write_file("calculator", function_call.args["file_path"], function_call.args["content"]))
#     elif function_call.name == "run_python_file":
#         if "args" in function_call.args:
#             print(run_python_file("calculator", function_call.args["file_path"]), function_call["args"])
#         else:
#             print(run_python_file("calculator", function_call.args["file_path"]))
    
#     else:
#         return types.Content(
#             role="tool",
#             parts=[
#                 types.Part.from_function_response(
#                     name=function_call.name,
#                     response={"error": f"Unknown function: {function_call.name}"},
#                 )
#             ],
#         )
