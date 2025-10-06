# Cisco AI Routing Analyzer

This project is a Python tool that connects to a Cisco IOS device, retrieves its routing table, and uses an AI model running on Ollama to analyze it for potential issues, provide a summary, and offer recommendations.

## Features

-   Connects to Cisco devices using SSH.
-   Fetches the IP routing table (`show ip route`).
-   Integrates with any Ollama-compatible language model for analysis.
-   Provides a detailed analysis including a summary, potential issues, and recommendations.

## Prerequisites

-   Python 3.6+
-   A running Ollama instance with a downloaded model (e.g., `llama3`).
-   A Cisco device with SSH enabled.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  **Create an environment file:**
    Make a copy of the example environment file and name it `.env`.
    ```bash
    cp .env.example .env
    ```

2.  **Edit the `.env` file:**
    Open the `.env` file with a text editor and fill in your specific details.

    ```dotenv
    # Cisco device credentials
    CISCO_HOST=your_cisco_device_ip
    CISCO_USERNAME=your_username
    CISCO_PASSWORD=your_password

    # Ollama configuration
    OLLAMA_HOST=http://localhost:11434  # URL of your Ollama instance
    OLLAMA_MODEL=llama3                 # The model you want to use (e.g., llama3, mistral)
    ```
    **Note:** Never commit your `.env` file to version control. The `.gitignore` file is already configured to prevent this.

## Usage

Once the installation and configuration are complete, you can run the main script:

```bash
python main.py
```

The script will then:
1.  Connect to your Cisco device.
2.  Fetch the routing table.
3.  Send the data to Ollama for analysis.
4.  Print the AI-generated analysis to your console.

---
*This tool is intended for educational and diagnostic purposes. Always review the AI-generated analysis carefully before making any changes to a production network.*