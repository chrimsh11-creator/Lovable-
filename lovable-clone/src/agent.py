import os
import google.generativeai as genai
from tools import file_system, dependency_management, web_interaction, image_generation

def load_system_prompt():
    """Loads the system prompt from the system_prompt.txt file."""
    with open("system_prompt.txt", "r") as f:
        return f.read()

def main():
    """The main function for the agent."""
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])

    # Model configuration
    generation_config = {
        "temperature": 0.9,
        "top_p": 1,
        "top_k": 1,
        "max_output_tokens": 2048,
    }

    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    ]

    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=generation_config,
        safety_settings=safety_settings,
        system_instruction=load_system_prompt(),
    )

    # Tool configuration
    tools = [
        file_system.search_files,
        file_system.write_file,
        file_system.line_replace,
        file_system.view_file,
        file_system.rename_file,
        file_system.delete_file,
        dependency_management.add_dependency,
        dependency_management.remove_dependency,
        web_interaction.download_to_repo,
        web_interaction.fetch_website,
        web_interaction.web_search,
        image_generation.generate_image,
        image_generation.edit_image,
    ]

    chat = model.start_chat()

    print("Lovable Agent Clone: Initialized. How can I help you today?")

    tool_functions = {
        "search_files": file_system.search_files,
        "write_file": file_system.write_file,
        "line_replace": file_system.line_replace,
        "view_file": file_system.view_file,
        "rename_file": file_system.rename_file,
        "delete_file": file_system.delete_file,
        "add_dependency": dependency_management.add_dependency,
        "remove_dependency": dependency_management.remove_dependency,
        "download_to_repo": web_interaction.download_to_repo,
        "fetch_website": web_interaction.fetch_website,
        "web_search": web_interaction.web_search,
        "generate_image": image_generation.generate_image,
        "edit_image": image_generation.edit_image,
    }

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        response = chat.send_message(user_input, tools=tools)

        for content in response:
            for part in content.parts:
                if part.function_call:
                    function_call = part.function_call
                    function_name = function_call.name
                    function_args = {key: value for key, value in function_call.args.items()}

                    if function_name in tool_functions:
                        function_to_call = tool_functions[function_name]
                        try:
                            function_response = function_to_call(**function_args)
                            response = chat.send_message(
                                [
                                    genai.types.Content(
                                        parts=[
                                            genai.types.Part(
                                                function_response=genai.types.FunctionResponse(
                                                    name=function_name,
                                                    response={"result": function_response},
                                                )
                                            )
                                        ]
                                    )
                                ]
                            )
                        except Exception as e:
                            print(f"Error calling function {function_name}: {e}")
                            response = chat.send_message(
                                [
                                    genai.types.Content(
                                        parts=[
                                            genai.types.Part(
                                                function_response=genai.types.FunctionResponse(
                                                    name=function_name,
                                                    response={"error": str(e)},
                                                )
                                            )
                                        ]
                                    )
                                ]
                            )
                elif part.text:
                    print(f"Agent: {part.text}")


if __name__ == "__main__":
    main()
