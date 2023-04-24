#coding=utf-8
import time
import datetime
import requests
from lxml import etree

info_url = "http://h1.nobbd.de/"
_date = datetime.datetime.now() - datetime.timedelta(days=1)

def get_info():
    r = requests.get(info_url)
    print(r.content)


def main():
    r = get_info()

        

if __name__ == '__main__':
    main()
