#!/usr/bin/env python3
"""Actor model — message passing concurrency simulation."""
from collections import deque
class Actor:
    def __init__(self,name):self.name=name;self.mailbox=deque();self.state={}
    def send(self,message):self.mailbox.append(message)
    def receive(self):
        if self.mailbox: return self.mailbox.popleft()
        return None
    def process(self,handler):
        msg=self.receive()
        if msg: handler(self,msg)
        return msg is not None
class ActorSystem:
    def __init__(self):self.actors={}
    def create(self,name):
        actor=Actor(name);self.actors[name]=actor;return actor
    def send(self,target,message):
        if target in self.actors: self.actors[target].send(message)
    def run(self,handler,max_steps=1000):
        for _ in range(max_steps):
            active=False
            for actor in self.actors.values():
                if actor.process(handler): active=True
            if not active: break
def main():
    sys=ActorSystem()
    a=sys.create("counter");a.state["count"]=0
    def handler(actor,msg):
        if msg=="inc": actor.state["count"]+=1
    for _ in range(5): sys.send("counter","inc")
    sys.run(handler);print(f"Count: {a.state['count']}")
if __name__=="__main__":main()
