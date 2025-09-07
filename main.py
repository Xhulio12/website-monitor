import os
import requests
import yaml
import logging
import datetime
from EmailSender import send_email

# Load all the websites in data.yaml
with open('data.yaml') as file:
    data = yaml.safe_load(file)

websites = data['websites']
broken_websites = []
today_date = datetime.datetime.now()
testing_time = today_date.strftime('%d-%m-%Y %H:%M:%S')

# Set up logging
logging_day = today_date.strftime('%d-%m-%Y')
error_log_file = f'logs/error_log_{logging_day}.txt'
info_log_file = f'logs/info_log_{logging_day}.txt'

# Create error logger
error_logger = logging.getLogger('error_logger')
error_logger.setLevel(logging.ERROR)
error_logger.propagate = False
error_handler = logging.FileHandler(error_log_file)
error_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
error_handler.setFormatter(error_formatter)
error_logger.addHandler(error_handler)

# Create info logger
info_logger = logging.getLogger('info_logger')
info_logger.setLevel(logging.INFO)
info_logger.propagate = False
info_handler = logging.FileHandler(info_log_file)
info_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
info_handler.setFormatter(info_formatter)
info_logger.addHandler(info_handler)

# Check if any websites are down
for website in websites:
    try:
        url = f'http://{website}/'
        response = requests.get(url, timeout=10)

        if response.status_code >= 400:
            broken_websites.append(website)
            error_logger.error(f"{website} returned status code {response.status_code}")
        else:
            info_logger.info(f"{website} is accessible (status code {response.status_code})")

    except requests.exceptions.RequestException as e:
        error_logger.error(f"Failed to check {website}: {e}")
        broken_websites.append(website)

# Send email if any website is down
if broken_websites:
    email_sent = send_email(broken_websites, testing_time, error_logger, info_logger)
    if not email_sent:
        error_logger.error("Failed to send notification email")

# Delete old logs
start_date = today_date - datetime.timedelta(31)

for entry in os.listdir('logs'):
    if not entry.endswith('.txt'):
        continue

    try:
        date_part = entry.replace('error_log_', '').replace('info_log_', '').replace('.txt', '')
        log_date = datetime.datetime.strptime(date_part, '%d-%m-%Y')

        if start_date > log_date:
            os.remove(f'logs/{entry}')
            info_logger.info(f"Deleted old log file: {entry}")

    except ValueError as e:
        error_logger.error(f"Could not parse date from log file {entry}: {e}")