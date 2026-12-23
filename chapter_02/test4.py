#!/usr/bin/env python3
#code=utf-8
ip = input('请输入要查询的IP地址：')
ip_list = ip.split('.')
print ('该IP地址属于' + ip_list[2] + '楼')