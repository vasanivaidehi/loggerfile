from logging import *

basicConfig(filename='app.log',
            level=DEBUG ,
            filemode='w',
            format="{asctime}:{message}:{levelname}:{name}:{process}:{lineno}",
            datefmt='%d-%b-%y %H:%M:%S',
            style="{")

debug("this is a debug message")
info("module 2 completed and  odule 3 is started")
warning("the warning message is displaying")
error("the error message is displaying")
critical("the critical message is displaying")