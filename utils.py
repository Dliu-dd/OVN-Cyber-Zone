import logging
import sys
import subprocess


logger = logging.getLogger('OVN-Zone-logger')
logger.setLevel(logging.INFO)
stdout_handler = logging.StreamHandler(sys.stdout)
stdout_handler.setLevel(logging.DEBUG)
stdout_handler.setFormatter(logging.Formatter('%(message)s'))
logger.addHandler(stdout_handler)


def info(msg: str):
    logger.info(f'[\033[34m*\033[0m] {msg}')


def success(msg: str):
    logger.info(f'[\033[32m+\033[0m] {msg}')


def warning(msg: str):
    logger.warning(f'[\033[33m-\033[0m] {msg}')


def error(msg: str):
    logger.error(f'[\033[31m!\033[0m] {msg}')


def run_command(cmd: str):
    return subprocess.check_output(cmd, shell=True)
