import paramiko
import time

def get_cisco_routing_table(host, username, password):
    """
    Connects to a Cisco device via SSH and retrieves the IP routing table.

    Args:
        host (str): The IP address or hostname of the Cisco device.
        username (str): The username for SSH authentication.
        password (str): The password for SSH authentication.

    Returns:
        str: The output of the 'show ip route' command, or None if an error occurs.
    """
    try:
        # Create an SSH client
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        # Connect to the device
        print(f"Connecting to {host}...")
        client.connect(hostname=host, username=username, password=password, timeout=10)
        print("Connection successful.")

        # Get an interactive shell
        shell = client.invoke_shell()

        # Disable pagination
        shell.send("terminal length 0\n")
        time.sleep(1)

        # Send the command to show the routing table
        shell.send("show ip route\n")
        time.sleep(2) # Wait for the command to execute

        # Read the output
        output = ""
        while shell.recv_ready():
            output += shell.recv(65535).decode('utf-8')

        return output

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

    finally:
        if client:
            client.close()
            print("Connection closed.")