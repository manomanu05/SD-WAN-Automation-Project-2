
#This script will fetch the mode of vSmart, is VSmart mode "CLI Mode" or "VManage Mode".  


import requests #"requests" library in Python is commonly used to send HTTP requests to web servers and work with their responses.
import json #When you import the "json" module in Python, it allows you to work with JSON (JavaScript Object Notation) data within your Python code.
from prettytable import PrettyTable #The PrettyTable module in Python allows you to create ASCII tables that are visually appealing when printed in the console or terminal. This can be particularly useful for displaying tabular data in a readable format.
from colorama import init, Fore, Style #The colorama library in Python is used to make ANSI escape character sequences (which control text formatting, colors, and other text attributes) work on Windows terminals. These sequences allow you to change the text color and style in the terminal output.


requests.packages.urllib3.disable_warnings()
#disable InsecureRequestWarning for the Unverified HTTPS request - because we 'verify=False' in the request
#By calling "requests.packages.urllib3.disable_warnings()", we are essentially telling urllib3 to suppress or disable warnings that might occur when making insecure connections, such as connections using SSL certificates that can't be verified.
#"urllib3" is responsible for handling the low-level details of HTTP connections, including things like SSL certificate validation and warnings related to insecure connections.

USERNAME="pythonadmin"
PASSWORD="admin"
# username and password for the login attempt.

# Authentication
login_url = 'https://192.168.100.203:8443/j_security_check'
#URL where the login request will be sent.

login_data = {'j_username' : USERNAME, 'j_password' : PASSWORD}
#This creates a dictionary containing the login credentials.
#login username and password will be provided from here.

response = requests.post(url=login_url, data=login_data, verify=False)
#This line sends a POST request to the specified login_url with the login data (login_data). 
#It uses the requests.post method to perform an HTTP POST request. 
#The verify=False argument tells requests to ignore SSL certificate verification (which can be a security risk).

if response.status_code != 200:
    print(f"Authentication failed: {response.text}")
    exit()

#This condition checks if the HTTP status code of the response is not equal to 200. In the context of HTTP, a status code of 200 typically means "OK" or a successful response.
#If the status code is not 200, print a message indicating authentication failure, along with the content of the response (response.text) and (exit) terminates the program immediately.
    
token1='JSESSIONID='+response.cookies.get_dict()['JSESSIONID']
#Assuming authentication was successful (no failure was detected), this line extracts the 'JSESSIONID' cookie from the response received after the login attempt. It then constructs a string called token1 containing the session ID.

print ('token1=',token1)
#prints out the session token1 (JSESSIONID) obtained after successful authentication.


# Get Token
token_url='https://192.168.100.203:8443/dataservice/client/token'
#URL where request will be made to obtain a X-XSRF-TOKEN.

headers = {'Cookie': token1,'content-type':'application/json'}
#This line sets up the headers for the request. 
#It includes a 'Cookie' header (token1 from the previous code) containing the session token (JSESSIONID) obtained after successful authentication. 
#It also sets the 'content-type' to 'application/json', indicating that the client expects JSON-formatted data in response.

response = requests.get(url=token_url, headers=headers, verify=False)
#This line sends a GET request to the specified token_url, using the provided headers. 
#It makes use of the requests.get method to perform an HTTP GET request. 
#The verify=False argument, as before, ignores SSL certificate verification.

if response.status_code != 200:
    print(f"Failed to get token: {response.text}")
    exit()
    
#This condition checks if the HTTP status code of the response is not equal to 200. In the context of HTTP, a status code of 200 typically means "OK" or a successful response.
#If the status code is not 200, print a message indicating the failure to retrieve the token, along with the content of the response (response.text) and (exit) terminates the program immediately.    
    
token2=response.text
#Assuming the request was successful, this line extracts the text content of the response received after the GET request to token_url. This content is expected to contain the token or information requested from the server.

print ('token2=',token2)
#prints out the session token2 (X-XSRF-TOKEN).


#fetch the mode of vSmart, is VSmart mode is CLI Mode or VManage Mode.   
#This script is performing a GET request to a specific URL (request_url) and process the response data in JSON format.

request_url='https://192.168.100.203:8443/dataservice/template/config/device/mode/vmanage?type=controller'
#URL where request will be made to create VPN List. 


headers = {'Content-Type': "application/json",'Cookie': token1, 'X-XSRF-TOKEN': token2}
#'Content-Type': 'application/json' specifies that the content being sent in the request body is in JSON format.
#'X-XSRF-TOKEN': token2 , CSRF (Cross-Site Request Forgery) protection or authorization, obtained earlier.
#'Cookie': token1,  for authentication/authorization, obtained earlier.


response = requests.get(url=request_url,headers=headers,verify=False)
#requests.get sends a GET request to the specified URL (request_url) with headers containing content type, session token (token1), and another token (token2).
#The verify=False argument disables SSL certificate verification for the request, which might pose a security risk and is generally not recommended in production environments.

print ("status:",response.status_code)
#prints the status code of the HTTP response.

print (json.dumps(response.json(),indent=4))
#prints the JSON-formatted content of the response




# Parse JSON response
Get_VSmart_Mode = response.json()
#The JSON response obtained from the GET request (response.json()) is stored in Get_VSmart_Mode

# Create a PrettyTable instance
table = PrettyTable()
#The code creates a PrettyTable instance to display tabular data.

table.field_names = ["deviceIP", "local-system-ip", "host-name", "uuid"]
#Sets column names for the table: "deviceIP", "local-system-ip", "host-name",  and  "uuid".

# Populate the table with device information
for device in Get_VSmart_Mode['data']:
#Loops through the data obtained from the JSON response (Get_VSmart_Mode['data']).

    # Add different colors for each column
    table.add_row([
    

        f"{Fore.GREEN}{device['deviceIP']}{Style.RESET_ALL}",
        f"{Fore.YELLOW}{device['local-system-ip']}{Style.RESET_ALL}",
        f"{Fore.RED}{device['host-name']}{Style.RESET_ALL}",
        f"{Fore.MAGENTA}{device.get('uuid', '')}{Style.RESET_ALL}"
       
    ])
#Formats each row with different colors for each column using Fore from colorama to visually distinguish the columns.
#Adds rows to the table with information from each device.

# Set color for the table headers
table.align['DeviceIP'] = 'l'  
table.align['Local-system-ip'] = 'l'  
table.align['Host-name'] = 'l'  
table.align['uuid'] = 'l'  

#Sets alignment for each column in the table.
#Prints the table displaying the device information with different colored columns for better readability.


# Print the table
init(autoreset=True)
print(table)
#prints the content of the response 





