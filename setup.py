from setuptools import setup

setup(
   name='bt_ccxt_store',
   version='1.0',
    description='CCXT Store for Backtrader by NikolayCo',
    url='https://github.com/Nikolayco/bt-ccxt-store',
    author='NikolayCo',
    author_email='',
   license='MIT',
   packages=['ccxtbt'],  
   install_requires=['backtrader','ccxt'],
)
