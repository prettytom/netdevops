import paramiko

username = input('Username:')
password = input('Password:')
f = open('ip.txt')

for ip in f.readlines():
    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_client.connect(hostname=ip.strip(), username=username, password=password)
    print("Successfully connect to", ip)