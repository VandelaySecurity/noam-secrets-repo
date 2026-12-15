import hashlib
import pickle
import subprocess

import requests
import yaml


def run(cmd):
    subprocess.call(cmd, shell=True)


def load(data):
    return pickle.loads(data)


def parse(text):
    return yaml.load(text)


def digest(value):
    return hashlib.md5(value.encode()).hexdigest()


def fetch(url):
    return requests.get(url, verify=False)
