
#This Script will create a Feature Template for vEdge device, will configure VPN interface Ethernet using this Template.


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


payload ={
	"templateType": "vpn-vedge-interface",
	"deviceType": [
		"vedge-cloud" #Device Type
	],
	"templateMinVersion": "15.0.0",
	
	
	"templateDefinition": {
		"if-name": {
			"vipObjectType": "object",
			"vipType": "constant",
			"vipValue": "ge0/2",  #Interface NAME
			"vipVariableName": "vpn_if_name"
		},
		"description": {
			"vipObjectType": "object",
			"vipType": "constant",
			"vipValue": "towards Test-1", #Interface Description
			"vipVariableName": "vpn_if_description"
		},
		"ip": {
			"address": {
				"vipObjectType": "object",
				"vipType": "constant",
				"vipValue": "172.16.1.1/24", #Interface IP Address
				"vipVariableName": "vpn_if_ipv4_address"
			},
			"secondary-address": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"address"
				]
			}
		},
		"dhcp-helper": {
			"vipObjectType": "list",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_dhcp_helper"
		},
		"flow-control": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "autoneg",
			"vipVariableName": "vpn_if_flow_control"
		},
		"clear-dont-fragment": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "false",
			"vipVariableName": "vpn_if_clear_dont_fragment"
		},
		"pmtu": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "false",
			"vipVariableName": "vpn_if_pmtu"
		},
		"mtu": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": 1500,
			"vipVariableName": "vpn_if_ip_mtu"
		},
		"static-ingress-qos": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_static_ingress_qos"
		},
		"tcp-mss-adjust": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_tcp_mss_adjust"
		},
		"mac-address": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_mac_address"
		},
		"speed": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "_empty",
			"vipVariableName": "vpn_if_speed"
		},
		"duplex": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "_empty",
			"vipVariableName": "vpn_if_duplex"
		},
		"shutdown": {
			"vipObjectType": "object",
			"vipType": "constant",
			"vipValue": "false",   #Unshut the Interface
			"vipVariableName": "vpn_if_shutdown"
		},
		"arp-timeout": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": 1200,
			"vipVariableName": "vpn_if_arp_timeout"
		},
		"autonegotiate": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "true",
			"vipVariableName": "vpn_if_autonegotiate"
		},
		"shaping-rate": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "qos_shaping_rate"
		},
		"qos-map": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "qos_map"
		},
		"tracker": {
			"vipObjectType": "list",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_tracker"
		},
		"bandwidth-upstream": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_bandwidth_upstream"
		},
		"bandwidth-downstream": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_bandwidth_downstream"
		},
		"block-non-source-ip": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "false",
			"vipVariableName": "vpn_if_block_non_source_ip"
		},
		"rewrite-rule": {
			"rule-name": {
				"vipObjectType": "object",
				"vipType": "ignore",
				"vipVariableName": "rewrite_rule_name"
			}
		},
		"tloc-extension": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipVariableName": "vpn_if_tloc_extension"
		},
		"icmp-redirect-disable": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "false",
			"vipVariableName": "vpn_if_icmp_redirect_disable"
		},
		"tloc-extension-gre-from": {
			"src-ip": {
				"vipObjectType": "object",
				"vipType": "ignore",
				"vipVariableName": "vpn_if_tloc-ext_gre_from_src_ip"
			},
			"xconnect": {
				"vipObjectType": "object",
				"vipType": "ignore",
				"vipVariableName": "vpn_if_tloc-ext_gre_from_xconnect"
			}
		},
		"access-list": {
			"vipType": "ignore",
			"vipValue": [],
			"vipObjectType": "tree",
			"vipPrimaryKey": [
				"direction"
			]
		},
		"policer": {
			"vipType": "ignore",
			"vipValue": [],
			"vipObjectType": "tree",
			"vipPrimaryKey": [
				"policer-name",
				"direction"
			]
		},
		"ip-directed-broadcast": {
			"vipObjectType": "object",
			"vipType": "ignore",
			"vipValue": "false",
			"vipVariableName": "vpn_if_ip-directed-broadcast"
		},
		"ipv6": {
			"access-list": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"direction"
				]
			},
			"address": {
				"vipObjectType": "object",
				"vipType": "ignore",
				"vipValue": "",
				"vipVariableName": "vpn_if_ipv6_ipv6_address"
			},
			"dhcp-helper-v6": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"address"
				]
			},
			"secondary-address": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"address"
				]
			}
		},
		"arp": {
			"ip": {
				"vipType": "ignore",
				"vipValue": [],
				"vipObjectType": "tree",
				"vipPrimaryKey": [
					"addr"
				]
			}
		},
		"vrrp": {
			"vipType": "ignore",
			"vipValue": [],
			"vipObjectType": "tree",
			"vipPrimaryKey": [
				"grp-id"
			]
		},
		"ipv6-vrrp": {
			"vipType": "ignore",
			"vipValue": [],
			"vipObjectType": "tree",
			"vipPrimaryKey": [
				"grp-id"
			]
		},
		"dot1x": {
			"vipType": "ignore",
			"vipObjectType": "node-only"
		}
	},
	
	"feature": "vmanage-default",
	"factoryDefault": "false",	
	"templateName": "Test-VPN-200-vEdge-1-Interface-ge0/2",	      #Template Name
	"templateDescription": "Test-VPN-200-vEdge-1-Interface-ge0/2"   #Templat Desc
	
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