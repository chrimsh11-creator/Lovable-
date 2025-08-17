import os
import json
import google.generativeai as genai
from tools import file_system, dependency_management, web_interaction, image_generation, debug

def load_system_prompt():
    """Loads the system prompt from the system_prompt.txt file."""
    with open("system_prompt.txt", "r") as f:
        return f.read()

def load_tools():
    """Loads the tool definitions from the tools.json file."""
    with open("tools.json", "r") as f:
        return json.load(f)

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

    tools = load_tools()

    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=generation_config,
        safety_settings=safety_settings,
        system_instruction=load_system_prompt(),
        tools=tools,
    )

    chat = model.start_chat()

    print("Lovable Agent Clone: Initialized. How can I help you today?")

    tool_functions = {
        "lov-add-dependency": dependency_management.add_dependency,
        "lov-search-files": file_system.search_files,
        "lov-write": file_system.write_file,
        "lov-line-replace": file_system.line_replace,
        "lov-download-to-repo": web_interaction.download_to_repo,
        "lov-fetch-website": web_interaction.fetch_website,
        "lov-view": file_system.view_file,
        "lov-read-console-logs": debug.read_console_logs,
        "lov-read-network-requests": debug.read_network_requests,
        "lov-remove-dependency": dependency_management.remove_dependency,
        "lov-rename": file_system.rename_file,
        "lov-delete": file_system.delete_file,
        "generate_image": image_generation.generate_image,
        "edit_image": image_generation.edit_image,
        "web_search": web_interaction.web_search,
        # "read_project_analytics" is not implemented
    }

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        result = chat.send_message(user_input)

        for content in result:
            for part in content.parts:
                if part.function_call:
                    function_call = part.function_call
                    function_name = function_call.name
                    function_args = {key: value for key, value in function_call.args.items()}

                    if function_name in tool_functions:
                        function_to_call = tool_functions[function_name]
                        try:
                            function_response = function_to_call(**function_args)
                            chat.send_message(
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
                            chat.send_message(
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
    # Note: To run this, you need to be in the `lovable-clone` directory
    # and have your GEMINI_API_KEY environment variable set.
    # Also, the agent will try to run npm commands, so you need node installed.
    # Example:
    # cd lovable-clone
    # export GEMINI_API_KEY="YOUR_API_KEY"
    # python -m src.agent
    main()
