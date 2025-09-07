# Website Uptime Monitor

This project checks the availability of a list of websites, logs errors, and sends an email notification if any of the websites are down.  
It also cleans up old logs automatically.

---

## Features
- ✅ Load websites from a `data.yaml` file  
- ✅ Check if websites are up and running  
- ✅ Log errors with timestamps into `logs/`  
- ✅ Send email notifications when websites are down  
- ✅ Automatically delete logs older than 31 days  

---

## Project Structure
   ```text
    ├── main.py              # Main script to check websites
    ├── EmailSender.py       # Utility to send email notifications
    ├── data.yaml            # List of websites to monitor
    ├── logs/                # Error logs (auto-generated)
    └── .env                 # Environment variables for email credentials
   ```

---

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/website-uptime-monitor.git
   cd website-uptime-monitor
   ```

2. **Install the requirements**
   ```bash
   pip install -r requirements.txt
   ```
   
3. **Create a .env file with your email credentials**
   ```env
    EMAIL=your-email@gmail.com
    RECEIVER_EMAIL=receiver-email@gmail.com
    APP_PASSWORD=your-app-password
    ```

4. **Add websites on data.yaml**
   ```yaml
    websites:
      - 'xhulioveizaj.com'
      - 'example.com'
     ```
   
##### ⚠️ Note:
* Use an App Password for Gmail instead of your real password.
* You can generate it under Google Account → Security → App passwords.


## Usage

##### Run the monitor:
   ```bash
   python main.py
   ```

#### Additional options
* You can create a .bat file (Windows) or shell script (Linux/Mac) to automate execution
* Set up a scheduled task or cron job to run the monitor at regular intervals