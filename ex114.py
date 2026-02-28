import urllib
import urllib.request
try:
    url = urllib.request.urlopen('https://pudim.com.br/')
except:
    print('o site não esta acessivel')
else:
    print('o site  esta acessivel')
