#coding=utf-8
print ('''请根据对应的号码选择一个路由协议:
1. RIP
2. IGRP
3. EIGRP
4. OSPF
5. IS-IS
6. BGP''')

option = input ('请输入你的选项(数字1-6):')
if option.isdigit() and 1 <= int(option) <= 6:
    if option == '1' or option == '2' or option == '3':
        print ('该路由协议属于距离矢量路由协议。')
    elif option == '4' or option == '5':
        print ('该路由协议属于链路状态路由协议。')
    else:
        print ('该路由协议属于路径矢量路由协议。')
else:
    print ('选项无效，程序终止。')