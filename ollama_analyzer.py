import requests
import json

def analyze_routing_table(routing_table_data, ollama_host, ollama_model):
    """
    Sends routing table data to Ollama for analysis.

    Args:
        routing_table_data (str): The routing table output from the Cisco device.
        ollama_host (str): The URL of the Ollama API endpoint.
        ollama_model (str): The name of the Ollama model to use for analysis.

    Returns:
        str: The analysis from Ollama, or an error message.
    """
    try:
        print("Sending routing data to Ollama for analysis...")

        prompt = f"""
        Here is the routing table from a Cisco IOS device. Please analyze it thoroughly.

        Your analysis should include:
        1.  **Summary:** A brief overview of the routing table.
        2.  **Potential Issues:** Identify any potential misconfigurations, errors, suboptimal routes, or security concerns.
        3.  **Recommendations:** Suggest improvements or corrective actions.
        4.  **Explanation:** Explain your findings in a clear and understandable way for a network administrator.

        Routing Table Data:
        ---
        {routing_table_data}
        ---
        """

        api_url = f"{ollama_host}/api/generate"
        payload = {
            "model": ollama_model,
            "prompt": prompt,
            "stream": False  # We want the full response at once
        }

        response = requests.post(api_url, json=payload)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        # The response from Ollama is a stream of JSON objects, we need to parse the final one
        full_response = response.json()
        analysis = full_response.get('response', 'No analysis content received.')

        print("Analysis received from Ollama.")
        return analysis

    except requests.exceptions.RequestException as e:
        error_message = f"Error connecting to Ollama at {ollama_host}: {e}"
        print(error_message)
        return error_message
    except Exception as e:
        error_message = f"An unexpected error occurred during analysis: {e}"
        print(error_message)
        return error_message