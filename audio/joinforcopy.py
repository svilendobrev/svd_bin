#!/usr/bin/env python
# -*- coding: utf-8 -*-
from __future__ import print_function #,unicode_literals
''' joflac [separator-piece1 [separator-piece2..]]
    separator-piece = име на файл в текущата директория, който започва нова част
        или (уникална) част от такова име за да не се пише цялото (напр. 05)
'''

import sys, subprocess, os, re
def optbool( *xx):
    for x in xx:
        if x in sys.argv: return sys.argv.remove( x ) or True

fake  = optbool( '-n', '--fake')
force = optbool( '-f', '--force')
link  = optbool( '-l', '--symlink')
azbuka= optbool( '-a', '--azbuka')

def call( *args, **ka):
    print( args)
    if not fake:
        return subprocess.run( *args, **ka)

exts = 'mp3 flac ogg aac wav'.split()

a__z = [ chr(x) for x in range(ord('a'),ord('z')+1)] #'abcdefgh..z'

marks = sys.argv[1:]
print( marks)
if azbuka:
    assert not marks, marks
    marks = a__z[ 1:]   #b..z

names = [ a__z.pop(0) ] #'a' [] if not azbuka else ['a']
parts = [[]]
for f in sorted( os.listdir()):
    name,ext= os.path.splitext(f)
    if ext[1:] not in exts: continue
    if not force and len( name)==1 and 'a' <= name <= 'z': continue
    if not azbuka and f in marks:
        marks.remove(f)
        parts.append([])
        names.append( a__z.pop(0))
    elif marks:
        for a in marks:
            if (a in f if a[0]!='^' else f.startswith( a[1:]) ) if not azbuka else (f[0].lower()==a):
                marks.remove(a)
                parts.append([])
                names.append( a if azbuka else a__z.pop(0))
                break
    parts[-1].append( f)

outs = []
for pp,name in zip( parts, names):
    if link:
        os.makedirs( name)#, exist_ok= True)
        for p in pp:
            print( name, p)
            os.symlink( '../'+p, name+'/'+p)
        continue
    out = name+'.wav'
    outs.append( name)
    r = call( [ 'sox', *pp, out, 'stat' ], text=True, stdout= subprocess.PIPE, stderr=subprocess.STDOUT )
    if r:
        for l in r.stdout.splitlines():
            if l.startswith( ('sox', 'Length')):
                print( ' >', re.sub( r'\.\d+', '', l ).replace( '(seconds):', 's: >>>>>' ))
    #if pp[0].endswith('mp3'):
    #    call( 'mpg123 -q --no-control -w'.split() + [ out, *pp ])
    #else:
    #    call( 'shntool join -o wav -a'.split() + [ name, *pp ])

if outs:
    call( 'make -f ~/src/bin/audio/makefile Q=4'.split() + [ o+'.mp3' for o in outs])

#mp2wav()        { mplayer -vc null -vo null -ao pcm:fast:file="${1//,/\\,}".wav "$@" ; }    #escape commas!
#$ export -f mp2wav ; parallel mp2wav ::: * ### *.{mp3,flac,wav}
#$ mau NOWAV=1 OUT=wav RATE=44100 2-01-песня-о-тревожной-молодости.mp3.wav-44100.sox.wav 2-09-Ех-дороги.mp3.wav-44100.sox.wav <<<< тва гълта целия процесор
# или
#$ mau RESAMPLE=1  eca.2-01-песня-о-тревожной-молодости.mp3.wav.wav

# vim:ts=4:sw=4:expandtab
