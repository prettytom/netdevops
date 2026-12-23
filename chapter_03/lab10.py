import os
hostname = 'www.qq.com'
response = os.system('ping -c 1 ' + hostname)
if response == 0:
    print(hostname, 'is reachable.')
else:
    print(hostname, 'is not reachable.')