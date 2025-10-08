import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_absolute_path(file_path):
    return os.path.join(ROOT_DIR, file_path)


def path_exists(file_path):
    return os.path.exists(file_path)


def get_env_var(var):
    return os.environ.get(var)


def mkdir(file_path):
    os.mkdir(file_path)


def get_home_dir():
    return os.path.expanduser("~")
