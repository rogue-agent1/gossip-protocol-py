#!/usr/bin/env python3
"""Gossip protocol — epidemic broadcast simulation."""
import random
class GossipNode:
    def __init__(self,id):self.id=id;self.data={};self.peers=[]
    def receive(self,key,value,version):
        if key not in self.data or self.data[key][1]<version:
            self.data[key]=(value,version);return True
        return False
    def gossip_round(self):
        if not self.peers or not self.data: return 0
        target=random.choice(self.peers);sent=0
        for k,(v,ver) in self.data.items():
            if target.receive(k,v,ver): sent+=1
        return sent
class GossipCluster:
    def __init__(self,n):
        self.nodes=[GossipNode(i) for i in range(n)]
        for node in self.nodes: node.peers=[p for p in self.nodes if p!=node]
    def propagate(self,key,value,origin=0,max_rounds=100):
        self.nodes[origin].receive(key,value,1)
        for r in range(max_rounds):
            total=sum(node.gossip_round() for node in self.nodes)
            if all(key in n.data for n in self.nodes): return r+1
        return max_rounds
def main():
    random.seed(42);cluster=GossipCluster(20)
    rounds=cluster.propagate("msg","hello")
    print(f"Propagated in {rounds} rounds to {sum(1 for n in cluster.nodes if 'msg' in n.data)} nodes")
if __name__=="__main__":main()
