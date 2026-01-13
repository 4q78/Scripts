This Python script performs a basic multi-threaded port scan on a target IP address.
It attempts to connect to ports 1–499 using TCP sockets and reports which ports are open. 
Threading is used to speed up the scanning process by checking multiple ports concurrently.

You can modify the for loop to specify the range of ports you want to scan.