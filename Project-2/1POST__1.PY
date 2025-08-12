
#This Script will create a Feature Template for vEdge device, will configure a new VPN using this Template.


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


payload = {
  "deviceType": [
    "vedge-cloud"   # Select Device Type
  ],
  "templateType": "vpn-vedge",
  "templateMinVersion": "15.0.0",
  
	
	"templateDefinition": {
		"vpn-id": {
			"vipObjectType": "object",
			"vipType": "constant",
			"vipValue": 200  #Service VPN Number
		},
		"name": {
			"vipObjectType": "object",
			"vipType": "constant",
			"vipValue": "Service VPN-200", #Service VPN Name
			"vipVariableName": "vpn_name"
		},
		"ecmp-hash-key": {
			"layer4": {
				"vipObjectType": "object",
				"vipType": "ignore",
				"vipValue": "false",
				"vipVariableName": "vpn_layer4"
			}
		},
		"tcp-optimization": {
			"vipObjectType": "node-only",
			"vipType": "ignore",
			"vipValue": "false",
			"vipVariableName": "vpn_tcp_optimization"
		},
		"nat64-global": {
			"prefix": {
				"stateful": {}
			}
		},
		"nat64": {
			"v4": {
				"pool": {
					"vipType": "ignore",
					"vipValue": [],
					"vipObjectType": "tree",
					"vipPrimaryKey": [
						"name"
					]
				}
			}
		},
		"host": {
			"vipType": "ignore",
			"vipValue": [],
			"vipObjectType": "tree",
			"vipPrimaryKey": [
				"hostname"
			]
		},
		"service": {
			"vipType": "ignore",
			"vipValue": [],
			"vipObjectType": "tree",
			"vipPrimaryKey": [
				"svc-type"
			]
		},
		"ip": {
			"route": {
				"vipType": "constant",
				"vipValue": [
					{
						"prefix": {
							"vipObjectType": "object",
							"vipType": "constant",
							"vipValue": "4.2.2.2/32",   #Static Host Based Route
							"vipVariableName": "vpn_ipv4_ip_prefix"
						},
						"next-hop": {
							"vipType": "constant",
							"vipValue": [
								{
									"address": {
										"vipObjectType": "object",
										"vipType": "constant",
										"vipValue": "90.1.1.12", #Next Hop Address of static route.
										"vipVariableName": "vpn_next_hop_ip_address_0"
									},
									"distance": {
										"vipObjectType": "object",
										"vipType": "ignore",
										"vipValue": 1,
										"vipVariableName": "vpn_next_hop_ip_distance_0"
									},
									"priority-order": [
										"address",
										"distance"
									]
								}
							],
							"vipObjectType": "tree",
							"vipPrimaryKey": [
								"address"
							]
						},
						"priority-order": [
							"prefix",
							"next-hop"
						]
					}
				],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"prefix"
				]
			},
			"gre-route": {},
			"ipsec-route": {}
		},
		"ipv6": {},
		"omp": {
			"advertise": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"protocol"
				]
			},
			"ipv6-advertise": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"protocol"
				]
			}
		}
	},


	"feature": "vmanage-default",
	"factoryDefault": "false",
	"templateName": "Test-VPN-200-vEdge-1",             #Template Name
	"templateDescription": "Test-VPN-200-vEdge-1"     #Template Desc.
	
}


#This Payload is the data that will be sent in the body of the POST request. This payload represents information needed for configuration.

headers = {'Accept': 'application/json', 'Content-Type': 'application/json', 'X-XSRF-TOKEN': token2, 'Cookie': token1}
#'Accept': 'application/json' indicates that the client expects JSON-formatted data in the response.
#'Content-Type': 'application/json' specifies that the content being sent in the request body is in JSON format.
#'X-XSRF-TOKEN': token2 , CSRF (Cross-Site Request Forgery) protection or authorization, obtained earlier.
#'Cookie': token1,  for authentication/authorization, obtained earlier.

response = requests.post(url, headers=headers, json=payload, verify=False)
#requests.post sends a POST request to the specified url using the provided headers and JSON-formatted payload
#verify=False argument disables SSL certificate verification.

if response.status_code != 200:
    print(f"Failed to create template: {response.text}")
    exit()
#if the response status code is not 200. If it's not 200, it prints an error message indicating that the creation of the template failed and (exit) terminates the program immediately.   

print(response.text)
#If the request is successful (status code 200), it prints the content of the response, which likely contains information about the created template.