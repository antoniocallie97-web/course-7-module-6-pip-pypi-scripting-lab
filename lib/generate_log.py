from datetime import datetime


def generate_log(log_data):
    """
    Creates a timestamped log file and writes entries to it.

    Args:
        log_data (list): List of strings to write.

    Returns:
        str: Generated filename.
    """
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    return filename