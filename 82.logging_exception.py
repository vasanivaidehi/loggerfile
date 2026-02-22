import logging

logging.basicConfig(level=logging.DEBUG,filename="app2.log",filemode='w')

try:
    age=int(input("enter your age:"))
except Exception as obj:
    logging.exception("exception detais:")