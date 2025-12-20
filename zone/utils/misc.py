import logging
import sys
import contextlib
import os
import subprocess


ZONE_BASE_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))

logger = logging.getLogger('OVN-Cyber-Zone')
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


def logging_new_line():
  logger.info('')


@contextlib.contextmanager
def change_workpath(path: str):
  current_path = os.getcwd()
  try:
    os.chdir(path)
    yield
  finally:
    os.chdir(current_path)


def run_shell_cmd(cmd: str):
  return subprocess.check_output(cmd, shell=True).decode()
