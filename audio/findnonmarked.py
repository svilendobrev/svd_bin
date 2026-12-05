#!/usr/bin/env python
# -*- coding: utf-8 -*-

'''
find subdirs of . (skipping 0/ {exclude_dirs})
which have .{include_exts} but have none of
 default: ./_/    nor ./_c5  nor {mp3*}/_c5
 --tlf  : ./mp34/ nor ./_tlf nor {mp3*}/_tlf

i.e. if exists acdc/tnt/_ , exists acdc/81/_c5 but NO acdc/mix/_c5 (and all them have *.mp3)
 -> acdc/mix
'''

import os, sys
from os.path import splitext, join, splitext, islink

def opt( *xx):
    for x in xx:
        if x in sys.argv: return sys.argv.remove( x ) or True

tlf = opt( '-t', '--tlf', '_tlf') and '_tlf'
links = opt( '--links', 'links', ) and 'links'
nosymlinks = opt( '--nosym', '--nosymlinks')

exclude_dirs = ''' 0 ne -ne
_
mp36
wav
moze
mozene
mozemix
ima
ima-best
'''
include_exts = 'mp3 flac ogg m4a'.split() if not links else ['mkv']
start_path = '.'

looked_dir = '_' if not tlf else 'mp34'
looked_file = links or tlf or '_c5'
looked_file_dirs = 'mp34 mp34s mp3s mp3'.split()

exclude_dirs = set( exclude_dirs.split() + looked_file_dirs + [ looked_dir ])

if 1: #def walk():
    for path,dirs,files in os.walk( start_path, followlinks= False):
        dirs.sort()
        files.sort()
        pp = path.split( '/')
        if exclude_dirs.intersection( pp): continue

        has_ext = any( splitext( f )[-1][1:].lower() in include_exts
                        and (not nosymlinks or not islink( join( path, f)))
                        for f in files )
        if not has_ext: continue
        if looked_dir in dirs:
            #if os.listdir( join( path, looked_dir)):   #not empty?
            continue
        if looked_file in files: continue
        if any( adir in dirs and looked_file in os.listdir( join( path, adir ))
                for adir in looked_file_dirs): continue
        print( path)

# vim:ts=4:sw=4:expandtab
