import os
from dotenv import load_dotenv
from cisco_connector import get_cisco_routing_table
from ollama_analyzer import analyze_routing_table

def main():
    """
    Main function to run the Cisco routing analysis tool.
    """
    # Load environment variables from .env file
    load_dotenv()

    # Get Cisco credentials from environment variables
    cisco_host = os.getenv("CISCO_HOST")
    cisco_username = os.getenv("CISCO_USERNAME")
    cisco_password = os.getenv("CISCO_PASSWORD")

    # Get Ollama configuration from environment variables
    ollama_host = os.getenv("OLLAMA_HOST")
    ollama_model = os.getenv("OLLAMA_MODEL")

    # Check if all required environment variables are set
    if not all([cisco_host, cisco_username, cisco_password, ollama_host, ollama_model]):
        print("Error: Missing required environment variables.")
        print("Please create a .env file based on .env.example and fill in the details.")
        return

    print("--- Step 1: Fetching Routing Table from Cisco Device ---")
    routing_table = get_cisco_routing_table(cisco_host, cisco_username, cisco_password)

    if routing_table:
        print("\n--- Step 2: Analyzing Routing Table with Ollama ---")
        # Clean up the initial command and prompt from the output before sending to Ollama
        lines = routing_table.splitlines()
        cleaned_routing_table = "\n".join(lines[1:-1]) # Adjust indices if shell prompt is different

        analysis = analyze_routing_table(cleaned_routing_table, ollama_host, ollama_model)

        print("\n--- Step 3: AI Analysis Result ---")
        print(analysis)
    else:
        print("\nCould not retrieve routing table. Please check the connection and credentials.")

if __name__ == "__main__":
    main()