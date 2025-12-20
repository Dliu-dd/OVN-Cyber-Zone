from zone.utils import container


interface_name = []
for name, container_info in container.get_containers_info():
  interface_name.append(container_info['veth'])

interfaces = '\\"' + '\\",\\"'.join(interface_name) + '\\"'
container_comand = f'python3 main.py [{interfaces}]'
print(f'docker run --rm -it --network host --name cic-ids cic-ids sh -c \'{container_comand}\'')
