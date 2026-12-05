#!/usr/bin/env python
# -*- coding: utf-8 -*-
from __future__ import print_function #,unicode_literals
import sys,re,os
import subprocess, glob
from svd_util import optz
from svd_util import lat2cyr
l2c = lat2cyr.zvuchene.lat2cyr
c2l = lat2cyr.zvuchene.cyr2lat

def fat( x): return x.replace( ':', '-')

optz.bool( 'fake',  '-n',   help= 'do nothing')
optz.bool( 'verbose', '-v', )
optz.text( 'command', '-c', default= 'mv', help= 'command to run (with args: newname oldname), builtins: mv renpy meyed3, default=%default')
##input- titles
optz.bool( 'enumerate',  '-e',   help= 'enumerate title-per-lines from 1 (e.g. if no numbers)')
optz.text( 'input_pattern', default= '(NUM[-._ ]+)?(<t>.*?)( TIME)?(EXT)?$', help= 'input pattern ~ re., names: n/umber t/itle y/ear a/rtist b:album; pre-processed: /=-, del spaces,",text after #')
##filenames- matching
optz.text( 'extensions',    default= 'mp3,flac,wav', help= 'file-extensions to match (comma-separated list), default=%default')
optz.list( 'paths', '-p',   help= 'paths to walk, may be multiple or glob, default=./')
optz.text( 'startswith',    default='',     help= 'filenames must start with this')
optz.bool( 'track',         help= 'add track-prefix')
optz.bool( 'first_number', '-1', help= 'force-use 1st/leftmost number in filename, default uses 2nd if any else 1st')
optz.bool( 'nosublevel',    help= 'dont match sub-levels like 2.1 or 2-1 as one number, only pure digits')
#optz.text( 'filename_pattern', help= f'file-name pattern, args: n/umber t/itle a/rtist b:album l:whole-line, default={f_by_number} (if not --noinnumber else {f_by_title})')
#optz.bool( 'zero_leading_number', help= f'file-numbering as 01 instead of 1, i.e. {f_by_number0}')
#optz.bool( 'nounder2space', help= 'do not turn _ into space')
##output-filenames
optz.bool( 'cyr2lat', )
optz.bool( 'lat2cyr', )
optz.bool( 'fat', help= 'replace : with -')
optz.text( 'separator',     default= '. ',  help= 'separator between number and title, default="%default"')
optz.bool( 'nonumber',      help= 'do not put number in name')
optz.bool( 'noextension',   help= 'do not put file-extension, e.g. with meyed3')
optz.text( 'artist_after_title',  help= 'separator to split into title and artist')
optz.bool( 'test' )
optz.help( '''
%prog [options] [-- ...command args]
   args after -- are passed to command
   ''')
#defaults = optz.oparser.defaults
_optz = optz
optz,argz = optz.get()

re_time = r'\d+:\d+'
re_time_only = re.compile('^'+re_time+'$')

optz.verbose = optz.verbose or optz.fake
print( '###', optz, argz)
extensions = optz.extensions.split(',')
re_EXT = r'\.(?P<ext>'+'|'.join( extensions)+')'
re_NUM1 = r'(?P<n>(?P<n1>\d+))'
re_NUM = re_NUM1[:-1] + r'([-.](?P<n2>\d+))?' + re_NUM1[-1]
re_input_pattern = (optz.input_pattern
                ).replace( 'EXT',   re_EXT
                ).replace( 'TIME',  re_time
                ).replace( 'NUM',   re_NUM,
                ).replace( '(<',    '(?P<'
                )
print( '::', re_input_pattern)
re_input_pattern = re.compile( re_input_pattern)

runs = []
used = {}

# only simple glob, fancy filtering as regexes later
all_files = {}  #usage
for p in optz.paths or ['.']:
    for e in extensions:
        all_files.update( dict.fromkeys( glob.glob( p.rstrip('/') + f'/{optz.startswith}*.{e}'), 0 ))

nn = 0
def line( l):
    l = l.strip()
    if not l: return
    l = l.split( '#')[0].strip()
    if not l: return
    l = l.replace( '/', '-')
    #if not optz.nounder2space: l = l.replace( '_', ' ') ??
    l = l.split()
    if re_time_only.match( l[-1]): l.pop()
    l = ' '.join( l)
    l = l.rstrip(' -:_,=')
    l = '_'.join( l.split('_'))
    l = l.replace( '"', '')
    l = l.replace( '/', '-')
    tags = {}
    m = re_input_pattern.match( l)
    if optz.verbose: print( l, m and m.groupdict())
    if m:
        ##n t y a l
        tags.update( (k,v if v is None else v.strip( '_ \t')) for k,v in m.groupdict().items())

    if optz.enumerate:
        global nn
        nn += 1
        n = nn
    else:
        n = tags.get('n')
        if not n: return
        if n.isdigit():
            n = int(n)
            assert not m.group('n2')
        else:   #??? 1-2 1.2 ?
            n1,n2 = m.group('n1','n2')
            assert n1 and n2, n
            n = (int( n1), int(n2) )
    tags['n'] = n   #int, or (int,int)

    if tags.get('t') and optz.fat:
        tags['t'] = fat( tags['t'])
    l = re.sub( re_EXT+'$', '', l)
    tags[ 'l' ] = l

    key = n #(tags.get( t ) or l) if optz.noinnumber or not n else n
    if optz.verbose: print( key, tags)
    return key, tags

nondigbefore = r'(?<!\d)'
anydig = re_NUM
anydig1= re_NUM1
nondigafter = r'(?!\d)'

def file2key( fname, first =False, nosub =False, test =False):
    f = re.sub( re_EXT+'$', '', fname)
    mm = list( re.finditer( nondigbefore + (anydig1 if nosub else anydig), f))[:2]
    if not mm: return None,None
    #print( f, ':', mm[-1], len(mm)>1 and mm[0])
    m = mm[0] if first else mm[-1]
    n1 = int( m.group( 'n1'))
    n2 = m.group( 'n2') if not nosub else None
    key = ( n1, int( n2) ) if n2 else n1
    if test: return key,mm
    return key,m

def test_innum():
    def t1( l, key, t =None):
        r = line( l)
        if key is None:
            assert r is None, l
        else:
            assert t
            k,tags = r
            assert k == key, (k, key, l, tags)
            assert t == tags.get( 't'), (t,tags, l)
    t1( '1.aa',      key= 1,     t= 'aa' )
    t1( '02.bb.wav', key= 2,     t= 'bb' )
    t1( '3 c5',      key= 3,     t= 'c5' )
    t1( '4dd',       key= None )
    t1( '5.1.e',     key= (5,1), t= 'e'  )
    t1( '6-02.f',    key= (6,2), t= 'f'  )
    t1( '07-3 g',    key= (7,3), t= 'g'      )
    t1( '8-4 h-78',  key= (8,4), t= 'h-78'   )
    t1( '9. ii 6-8', key= 9,     t= 'ii 6-8' )

def test_filenum():
    def tf( f, n, first =False, nosub =False):
        k,mm = file2key( f, first= first, nosub= nosub, test =True)
        #print( f, n, ':', mm[-1], len(mm)>1 and mm[0])
        if k !=n: print( 'err', k, f'exp={n}', f, ':', mm[-1], len(mm)>1 and mm[0])
    tf( 'a.wav'             ,   n=None  )
    tf( '1.a.wav'           ,   n=1     )
    tf( './11.a.wav'        ,   n=11     )
    tf( './t07-s9.mp3'      ,   n=9)
    tf( './t03.mp3'         ,   n=3)
    tf( './t04.mp3'         ,   n=4)    #wrong if .mp3 kept - matches 3!
    tf( '2_b.wav'           ,   n=2     )
    tf( '03_c.wav'          ,   n=3     )
    tf( 't4.wav'            ,   n=4     )
    tf( '5.1.wav'           ,   n=(5,1) )
    tf( 't5.2.wav'          ,   n=(5,2) )
    tf( 't5.3aa.wav'        ,   n=(5,3) )
    tf( 't5.4 aa.wav'       ,   n=(5,4) )
    tf( 't5.6. aa.wav'      ,   n=(5,6) )
    tf( 't6-f7.wav'         ,   n=7     )
    tf( 't7-t8.wav'         ,   n=8     )
    tf( 't8-g9.1.ss.wav'    ,   n=(9,1) )
    tf( 't8 9.2.ss.wav'     ,   n=(9,2) )
    tf( 't9-t10.wav'        ,   n=10    )
    tf( 't9t11.wav'         ,   n=11    )
    tf( 't9tric13.wav'      ,   n=13    )
    tf( 't9-t2.wav'         ,   n=2     )
    tf( 't9-t02.wav'        ,   n=2     )
    tf( 't09-t02.wav'       ,   n=2     )
    tf( 't09-t2.wav'        ,   n=2     )
    tf( 't10-ooo2.wav'      ,   n=2     )
    tf( 't9. 88 ants.wav'   ,   n=9     ,first=1)   #tricky-ok
    tf( '5_667.wav'         ,   n=5     ,first=1)   #tricky-ok
    tf( 't5.4.666.wav'      ,   n=(5,4) ,first=1)   #tricky-ok
    tf( 't5.6_667.wav'      ,   n=(5,6) ,first=1)   #tricky-ok
    tf( '5.666.wav'         ,   n=5     ,first=1, nosub=1)   #tricky--ok
    tf( 't8-9.2.ss.wav'     ,   n=(9,2)         )   #noway
    tf( 't8-9-3.ss.wav'     ,   n=(9,3)         )   #noway

if optz.test:
    test_innum()
    test_filenum()
    raise SystemExit

def key2str( key):
    return '%02d' % key if not isinstance( key, tuple) else '%02d-%02d' % key

all_lines = {}
for l in sys.stdin:
    r = line( l)
    if not r: continue
    key, tags = r
    all_lines[ key ] = tags

assert all_lines, 'no input_pattern match.. try --enumerate , or --input_pattern ?'

for f in sorted( all_files):
    key,m = file2key( f, first= optz.first_number, nosub= optz.nosublevel)
    if optz.verbose: print( key, m, f)
    tags = all_lines.get( key)
    if not tags:
        print( '? unmatched:', f)
        continue
    newf = f[:m.start()] + ('' if optz.nonumber else (key2str( key) + optz.separator)) + (tags.get('t') or l) + ('' if optz.noextension else '.'+f.split('.')[-1])
    print( f.ljust( 40), '>>', newf)
    runs.append( (tags, argz, newf, f))

#separate exec from file-find..

for (tags, argz, newf, f) in runs:
    if optz.command == 'mv':
        if not optz.fake and f != newf:
            os.rename( f, newf)
    #elif optz.command == 'renpy':
    #    oparser = _optz.oparser
    #    _optz.make()
    #    import rename
    #    rename.run( argz + args + files)
    #    _optz.oparser = oparser
    elif optz.command.lower().startswith( 'mey'):   #meyd3
        #for f in files:
            meyed3_tags = 'meyeD3 --v12 --encv1=cp1251 --to-v2.3 --encoding=utf16 --remove-all-comments'.split()
            t = tags.get('t') or newf #args[1] #'.'.join( args[1].split('.')[1:-1]).strip()
            a = tags.get('a')
            if optz.artist_after_title:
                ta = t.split( optz.artist_after_title, 1)
                if len(ta) == 2:
                    t,a = [x.strip() for x in ta]
                    tags.update( t=t,a=a)
            for k,v in tags.items():
                if isinstance( v,str):
                    v = v.replace('_',' ').strip()
                    if optz.cyr2lat: v = c2l(v)
                    elif optz.lat2cyr: v = l2c(v)
                    if optz.fat: v = fat(v)
                    tags[k] = v
            if optz.nonumber: tags.pop('n',0)
            TAGS_OPTS = dict( ((k,k) for k in 'nta'), b='A',y='Y')
            sargs = meyed3_tags + argz
            for k,v in sorted( tags.items()):
                if k in TAGS_OPTS and v:
                    if k=='n': v= str(v).replace( '-','')
                    sargs += [ '-'+TAGS_OPTS[k], str(v) ]
            sargs += [f]
            if optz.verbose: print( '>>', *sargs)
            if not optz.fake:
                subprocess.call( sargs)
    elif optz.command:
        if not optz.fake:
            subprocess.call( optz.command.split() + argz + [ newf, f ] )

# vim:ts=4:sw=4:expandtab
