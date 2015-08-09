#!/usr/bin/python

import urllib2

f = open("imovie_project_proxies2.txt")
fns = []
for s in f:
    s = s.strip()
    temp = urllib2.unquote(s).split("/")
    try:
#        print "%s\t%s\t%s\t%s" % (temp[1], temp[5], temp[7], temp[8])
#        print temp[1],
#        print temp[-2]
	fns.append(temp[8])
    except:
        print
   
for fn in fns:
	print fn 
