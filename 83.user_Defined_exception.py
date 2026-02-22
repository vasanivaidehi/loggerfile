import logging

logging.basicConfig(filename='app3.log',
            level=logging.DEBUG ,
            filemode='w',
            format="{asctime}:{message}:{levelname}:{name}:{process}:{lineno}",
            datefmt='%d-%b-%y %H:%M:%S',
            style="{")

class AccessDenied(Exception):
    pass

try:
    age=int(input("enter your age"))
    if age<18:
        raise AccessDenied("Access Denied!")
    logging.info(f"a user having age :{age} has logged in")

except Exception as obj:
    logging.exception("exceptioin ocuured")