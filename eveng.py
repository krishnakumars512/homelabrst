from evengsdk.client import EvengClient
import time

# client = EvengClient("192.168.31.9", log_file="test.log", ssl_verify=False, protocol="http")
# client.login(username="admin", password="eve")

# lab_path = "root/IPRULERS-CCIE-SEC-V61.unl"

# IPRULERS-CCIE-SEC-V61.unl --- 10.0.7.27
# IPRULERS-CCIE-SEC-V61.unl - 10.0.2.20

# client.api.stop_all_nodes(lab_path)
# time.sleep(10)
# client.api.wipe_all_nodes(lab_path)
# time.sleep(10)
# client.api.start_all_nodes(lab_path)

import yaml
from evengsdk.client import EvengClient
import time

def node_action(ip, labpath, user, password, action):
  client = EvengClient(ip, log_file="test.log", ssl_verify=False, protocol="http")
  client.login(username="admin", password="eve")
  if action == 'stop':
     client.api.stop_all_nodes(labpath)
  elif action == 'wipe':
     client.api.wipe_all_nodes(labpath)
  elif action == 'start':
     client.api.start_all_nodes(labpath)

with open('vars.yaml', 'r') as f:
    data = yaml.load(f, Loader=yaml.SafeLoader)

for eve in data['eveng']:
    print(eve['eve_ip'])
    node_action (eve['eve_ip'],eve['lab_path'],eve['user',eve['password']],"stop")
    time.sleep(10)
    node_action (eve['eve_ip'],eve['lab_path'],eve['user',eve['password']],"wipe")
    time.sleep(10)
    node_action (eve['eve_ip'],eve['lab_path'],eve['user',eve['password']],"start")



     

