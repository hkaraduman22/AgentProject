import logging

logging.basicConfig(filename='data_processing.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def calculate_value(item):
    """Calculates a new value based on the input item."""
    return item * 1.15

def format_output(value):
    """Formats the calculated value into a readable string."""
    return f"Total: {value:.2f}"

def log_results(results):
    """Logs the processed results to a file."""
    try:
        with open("processed_data.log", "a") as f:
            f.write(str(results) + "\n")
        logging.info(f"Results successfully logged: {results}")
    except IOError as e:
        logging.error(f"Error writing to log file: {e}")

def process_data_clean(data):
    """Processes a list of numerical data, calculates new values, and logs them."""
    processed_results = []
    for item in data:
        calculated_val = calculate_value(item)
        formatted_str = format_output(calculated_val)
        print(formatted_str)
        processed_results.append(calculated_val)
    log_results(processed_results)
    return processed_results
