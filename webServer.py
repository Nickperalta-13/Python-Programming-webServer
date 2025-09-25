# Import socket module 
from socket import *
# In order to terminate the program
import sys

def webServer(port=13331):
    serverSocket = socket(AF_INET, SOCK_STREAM)
    
    # Prepare a server socket
    serverSocket.bind(("", port))
    serverSocket.listen(1)  # Fill in start - Server is now listening for connections - Fill in end

    while True:
        # Establish the connection
        print('Ready to serve...')
        connectionSocket, addr = serverSocket.accept()  # Fill in start - Accepting incoming connections - Fill in end
        
        try:
            message = connectionSocket.recv(1024).decode()  # Fill in start - Receiving client request - Fill in end
            filename = message.split()[1]  # Extract requested filename
            
            # Open the client-requested file in binary mode
            f = open(filename[1:], "rb")  # Fill in start - Open file in binary mode - Fill in end
            
            # Constructing HTTP response headers for successful requests
            response_header = b"HTTP/1.1 200 OK\r\n"  # Status line
            response_header += b"Content-Type: text/html; charset=UTF-8\r\n"  # Content type
            response_header += b"Server: MyWebServer\r\n"  # Server header
            response_header += b"Connection: close\r\n"  # Connection header
            response_header += b"\r\n"  # End of headers
            
            outputdata = f.read()  # Read file content
            f.close()

            # Send the response headers and file content in a single command
            connectionSocket.sendall(response_header + outputdata)  # Fill in start - Send full response - Fill in end
            
            connectionSocket.close()  # Closing the connection socket
        
        except Exception as e:
            # Constructing HTTP response for a missing file (404 Not Found)
            response_header = b"HTTP/1.1 404 Not Found\r\n"  # Status line
            response_header += b"Content-Type: text/html\r\n"  # Content type
            response_header += b"Server: MyWebServer\r\n"  # Server header
            response_header += b"Connection: close\r\n"  # Connection header
            response_header += b"\r\n"  # End of headers

            error_message = b"<html><body><h1>404 Not Found</h1></body></html>"  # HTML response
            connectionSocket.sendall(response_header + error_message)  # Fill in end

            # Close the client socket after sending 404 response
            connectionSocket.close()  # Fill in start - Close socket - Fill in end

    # Commenting out the below (some use it for local testing). It is not required for Gradescope, 
    # and some students have moved it erroneously in the While loop. 
    # DO NOT PLACE ANYWHERE ELSE AND DO NOT UNCOMMENT WHEN SUBMITTING, YOU ARE GONNA HAVE A BAD TIME
    #serverSocket.close()
    #sys.exit()  # Terminate the program after sending the corresponding data

if __name__ == "__main__":
    webServer(13331)
