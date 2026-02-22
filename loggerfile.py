import logging
import sys

logging.basicConfig(filename='app1.log',
                    filemode='w',
                    format="{asctime}:{message}:{levelname}:{name}:{process}:{lineno}",
                    datefmt='%d-%b-%y %H:%M:%S',
                    style="{")

logger=logging.getLogger("vaidehi")

logger.setLevel(10)
logger.info("this is information")
logger.error("this is a error message")