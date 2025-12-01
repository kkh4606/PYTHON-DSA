import logging


logger = logging.getLogger(__name__)

# logfilename, level, format
file_handler = logging.FileHandler("sample.log")
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s : %(name)s : %(message)s")

# add formatter to file handler
file_handler.setFormatter(formatter)
stream_handler = logging.StreamHandler()


logger.addHandler(file_handler)
logger.addHandler(stream_handler)


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):

    try:
        result = x / y

    except ZeroDivisionError:
        logger.exception("Tried to divide by zero")
    else:
        return result


add_result = add(1, 2)
logger.debug(f"Add: {1} + {2} = {add_result}")

sub_result = sub(2, 3)
logger.debug(f"Sub: {2} - {3} = {sub_result}")

mul_result = mul(3, 4)
logger.debug(f"Mul: {3} x {4} = {mul_result}")


div_result = div(2, 0)
logger.debug(f"Div: {2} / {0} = {div_result}")
