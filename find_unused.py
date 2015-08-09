#!/usr/bin/python

f = open("extr_files.txt")
extr_files = []
for s in f:
	s = s.strip().lower()
	extr_files.append(s)

f = open("apple-event-files.txt")

for s in f:
	s = s.strip().lower()
	fn = s.split("/")[-1]
	if fn not in extr_files:
		print s
