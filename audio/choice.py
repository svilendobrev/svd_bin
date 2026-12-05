#!/usr/bin/env python
# -*- coding: utf-8 -*-
#from __future__ import print_function #,unicode_literals
import os
exclude_dirs = set( '0 ne -ne mp36 mp34 _ mozene'.split() )
include_exts = 'mp3 flac ogg m4a'.split()
def walk():
    for path,dirs,files in os.walk( '.', followlinks= False):
        pp = path.split( '/')
        if exclude_dirs.intersection( pp): continue
        for f in files:
            if os.path.splitext( f )[-1][1:].lower() in include_exts:
                yield path
                break


#=`find . -regextype posix-egrep -iregex '.*/(0|ne|mp36)' -prune -o -iregex '.*\.(mp3|flac|ogg|m4a)' -print | python -c '
import random
random.seed()
#random.seed( random.random())
r = sorted( set( walk() ))
for a in range( random.randint( 2,7)):
    random.shuffle( r)

import sys, termios, tty
fdInput = sys.stdin.fileno()
termAttr = termios.tcgetattr(0)
def read1(): #OMG https://stackoverflow.com/questions/510357/how-to-read-a-single-character-from-the-user#52461891
    tty.setraw( fdInput)
    ch = sys.stdin.buffer.raw.read(4).decode( sys.stdin.encoding)
    if len(ch) == 1:
        if ord(ch[0]) in (3,4,27,28): #ctrl-c ctrl-d esc ctrl-\
            ch = None
    #   if ord(ch) < 32 or ord(ch) > 126: ch = ord(ch)
    #elif ord(ch[0]) == 27: ch = '\033' + ch[1:]
    termios.tcsetattr( fdInput, termios.TCSADRAIN, termAttr)
    #print() # ord(ch[0]), len(ch))
    return ch

for path in r:
    print( path+' ?', file= sys.stderr)
    a = read1()
    if a is None: break
    if a.lower() in 'dyдъ':
        print( path)
        break

# vim:ts=4:sw=4:expandtab
