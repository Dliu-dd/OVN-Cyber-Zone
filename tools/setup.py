import os

from zone.utils import container
from zone.utils import misc


def main():
  if not container.is_image_exist('mtx/ubuntu-22-base'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/ubuntu-22-base')):
      os.system('docker build -t mtx/ubuntu-22-base .')

  if not container.is_image_exist('ovn-cyber-zone/intra-dns'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/intra/dns')):
      os.system('docker build -t ovn-cyber-zone/intra-dns .')
  if not container.is_image_exist('ovn-cyber-zone/intra-web'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/intra/web')):
      os.system('docker build -t ovn-cyber-zone/intra-web .')
  if not container.is_image_exist('ovn-cyber-zone/intra-db'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/intra/db')):
      os.system('docker build -t ovn-cyber-zone/intra-db .')
  if not container.is_image_exist('ovn-cyber-zone/intra-mail'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/intra/mail')):
      os.system('docker build -t ovn-cyber-zone/intra-mail .')
  if not container.is_image_exist('ovn-cyber-zone/intra-client'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/intra/client')):
      os.system('docker build -t ovn-cyber-zone/intra-client .')
  if not container.is_image_exist('ovn-cyber-zone/intra-hacker'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/intra/hacker')):
      os.system('docker build -t ovn-cyber-zone/intra-hacker .')

  if not container.is_image_exist('ovn-cyber-zone/dmz-dns'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/dmz/dns')):
      os.system('docker build -t ovn-cyber-zone/dmz-dns .')
  if not container.is_image_exist('ovn-cyber-zone/dmz-web'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/dmz/web')):
      os.system('docker build -t ovn-cyber-zone/dmz-web .')
  if not container.is_image_exist('ovn-cyber-zone/dmz-auth'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/dmz/auth')):
      os.system('docker build -t ovn-cyber-zone/dmz-auth .')
  
  if not container.is_image_exist('ovn-cyber-zone/inter-dns'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/inter/dns')):
      os.system('docker build -t ovn-cyber-zone/inter-dns .')
  if not container.is_image_exist('ovn-cyber-zone/inter-hackmd'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/inter/hackmd')):
      os.system('docker build -t ovn-cyber-zone/inter-hackmd .')
  if not container.is_image_exist('ovn-cyber-zone/inter-client-1'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/inter/client-1')):
      os.system('docker build -t ovn-cyber-zone/inter-client-1 .')
  if not container.is_image_exist('ovn-cyber-zone/inter-client-1'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/inter/client-1')):
      os.system('docker build -t ovn-cyber-zone/inter-client-1 .')
  if not container.is_image_exist('ovn-cyber-zone/inter-client-2'):
    with misc.change_workpath(os.path.join(misc.ZONE_BASE_PATH, 'assets/inter/client-2')):
      os.system('docker build -t ovn-cyber-zone/inter-client-2 .')
