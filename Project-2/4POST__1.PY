
#This Script will attach Device Template to vEdge-1. 


import requests #"requests" library in Python is commonly used to send HTTP requests to web servers and work with their responses.
import json #When you import the "json" module in Python, it allows you to work with JSON (JavaScript Object Notation) data within your Python code.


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



#Create Feature Template.
#This code segment is constructing a payload and sending a POST request to a specific URL (url) using the requests library.

url = "https://192.168.100.203:8443/dataservice/template/feature"
#URL where request will be made to create VPN List.


# Attaching Device Template to vEdge-1.

url = "https://192.168.100.203:8443/dataservice/template/device/config/attachfeature"

payload = {
  "deviceTemplateList": [
    {
      "templateId": "3088bbb0-b359-4dca-9b75-e7e6e4ed0a08", #Device Template ID of vEdge
      "device": [
        {
          
          "csv-deviceId": "62140cfd-e67c-bb19-8659-432fd9231fc9", #UUID of vEdge 
          "csv-deviceIP": "100.100.100.11", # DeviceIP of vEdge
          "csv-host-name": "vEdge-1",  #Hostname        
          "/0/vpn-instance/ip/route/0.0.0.0/0/next-hop/core-router-Next-Hop/address": "10.1.1.1",
          "/0/ge0/0/interface/ip/address": "10.1.1.2/30",
          "//system/clock/timezone": "Australia/Melbourne",
          "//system/host-name": "vEdge-1",
          "//system/system-ip": "100.100.100.11",
          "//system/site-id": "1",
        
        }
      ],
      "isEdited": False,
      "isMasterEdited": False
    }
  ]
}

    
headers = {'Accept': 'application/json', 'Content-Type': 'application/json', 'X-XSRF-TOKEN': token2, 'Cookie': token1}

response = requests.post(url, headers=headers, json=payload, verify=False)

if response.status_code != 200:
    print(f"Failed to create template: {response.text}")
    exit()

print(response.text)