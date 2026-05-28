'''
Ethernet learning switch in Python.

Note that this file currently has the code to implement a "hub"
in it, not a learning switch.  (I.e., it's currently a switch
that doesn't learn.)
'''
import switchyard
from switchyard.lib.userlib import *
import collections


def learn_mac_address(eth_table, src_mac, fromIface, max_table_size):
    """
    学习源MAC地址并更新转发表。
    """
    if len(eth_table) == max_table_size and src_mac not in eth_table:
        eth_table.popitem(last=False)
    eth_table[src_mac] = fromIface

def forward_packet(net, packet, dst_mac, fromIface, eth_table, my_interfaces):
    """
    转发数据包或进行泛洪。
    """
    if dst_mac in eth_table:
        out_iface = eth_table[dst_mac]
        log_info(f"Sending packet {packet} to {out_iface}")
        net.send_packet(out_iface, packet)
    else:
        for intf in my_interfaces:
            if fromIface != intf.name:
                log_info(f"Flooding packet {packet} to {intf.name}")
                net.send_packet(intf.name, packet)

def main(net: switchyard.llnetbase.LLNetBase):
    my_interfaces = net.interfaces()
    mymacs = [intf.ethaddr for intf in my_interfaces]
    eth_table = collections.OrderedDict()
    max_table_size = 5  # 设置转发表的最大容量

    while True:
        try:
            _, fromIface, packet = net.recv_packet()
        except NoPackets:
            continue
        except Shutdown:
            break

        log_debug(f"In {net.name} received packet {packet} on {fromIface}")
        eth = packet.get_header(Ethernet)
        if eth is None:
            log_info("Received a non-Ethernet packet?!")
            continue

        # 学习源MAC地址
        src_mac = eth.src
        learn_mac_address(eth_table, src_mac, fromIface, max_table_size)
        log_info(f"Learned {src_mac} is at {fromIface}")

        # 检查目标MAC地址并转发数据包
        dst_mac = eth.dst
        if dst_mac in mymacs:
            log_info("Received a packet intended for me")
        else:
            forward_packet(net, packet, dst_mac, fromIface, eth_table, my_interfaces)

    net.shutdown()