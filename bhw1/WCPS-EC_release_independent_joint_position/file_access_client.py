#!/usr/bin/env 
# coding: utf-8
import sys
import socket
import os
import time
import math
import numpy
from datetime import datetime
last_num_lines = 0
num_lines = 0
while True:

  last_num_lines = num_lines
  num_lines = 0
  with open('sensor_data.txt', 'r') as sensor_file:
    for line in sensor_file:
          num_lines += 1
  
  if last_num_lines!=num_lines and num_lines>0:
    with open('sensor_data.txt', 'r') as sensor_measurement:
      sensor_data = (list(sensor_measurement)[-1])
    
    # --- 开始记录端到端时延 ---
    start_time = time.time()
    
    sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server_address = ('172.20.10.4',8000) #IP address of Linux
    sock.connect(server_address)
    sock.sendall(sensor_data.encode('utf-8'))
    control_command = sock.recv(30).decode('utf-8')
    if control_command:
      command_file = open('control_command.txt', 'w')              
      command_file.write(control_command)
      command_file.close()

    sock.close()
    
    # --- 结束记录端到端时延 ---
    end_time = time.time()
    latency_ms = (end_time - start_time) * 1000
    print(f"Round {num_lines}: End-to-End Latency = {latency_ms:.2f} ms")
    
    # 将时延数据追加保存到文件中，方便后续求平均值或画图
    with open('latency_log.txt', 'a') as f:
        f.write(f"{latency_ms:.2f}\n")
        
