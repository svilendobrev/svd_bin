#!/usr/bin/env python
# -*- coding: utf-8 -*-

'''
търси подпапки на ./ (пропускайки папки 0/ {exclude_dirs})
които имат ./_tlf (ИЛИ се казват ./mp34)
 и копира/свързва *.mp3 в тях
 към ново дърво в целта, махайки междинни нива /mp3*/
ако целевите съществуват (напр. повторно пускане), ги обновява само ако са по-стари
(и не закача целеви които ги няма в източника)

т.е. ако има mix/mp3s/_tlf , има rok/81/_tlf , няма rok/90/mp34/_tlf , няма mix/95/_tlf (и всички имат *.mp3)
./rok/81/*.mp3      -> цел/rok/81/*.mp3
./mix/mp3s/*.mp3    -> цел/mix/*.mp3     # без междинно ниво /mp3s/
./rok/90/mp34/*.mp3 -> цел/rok/90/*.mp3  # без междинно ниво /mp34/
./mix/95/*.mp3      -> пропускат се

т.е. ако има mix/mp3s/_c5  , има rok/81/_c5  , няма rok/ole/9*/_/_c5 , няма mix/95/_c5 (и всички имат *.mp3)
./rok/81/*.mp3              -> цел/rok/81/*.mp3
./mix/mp3s/*.mp3            -> цел/mix/*.mp3
./mix/95/*.mp3              -> пропускат се
./rok/ole/90/_/a.mp3        -> цел/rok/ole/90.mp3        #A ако е самотно а.mp3 - без 2 междинни нива и без префикс a ; мин.2 нива
./rok/ole/91/_/[a-z].mp3    -> цел/rok/ole/91-[a-z].mp3  #B не е самотно a.mp3 - без 2 междинни нива
./rok/ole/92/_/[a-z]*.mp3   -> цел/rok/ole/92-*.mp3      #C без 2 междинни ниво ??? и без префикс [a-z] ???
./rok/ole/_/a.mp3           -> цел/rok/ole/a.mp3         #D без 1 междинно ниво ; мин.2 нива
./rok/ole/_/b93.mp3         -> цел/rok/ole/b93.mp3       #E без 1 междинно ниво ; мин.2 нива
нивата се броят вътре навън до папка с ./_list

тест:
#вълдобрев.. има ./опус/_ и ./_
-bg/разни
'''

from os.path import join, exists, getsize, realpath
import sys, shutil, os
#import optz
def opt( *xx):
    for x in xx:
        if x in sys.argv: return sys.argv.remove( x ) or True

size_only = opt( '--size-only', '--size')
fake = opt( '-n', '--fake') or size_only
show_paths  = not opt( '-p', '--paths-hide', '--paths')
show_files  = not opt( '-f', '--files-hide', '--files')
show_levels = opt( '--levels',)
flat_singles= opt( '--singles', '--abc')
show_exists = opt( '-e', '--exists-show', '--exists')
symlink     = opt( '-s', '--symlink')
hrdlink     = opt( '-l', '--link', )

tlf = opt( '--tlf', '_tlf')

listmark = '_list'
marker_file = '_tlf' if tlf else '_c5'
marker_dir  = 'mp34' if tlf else '_'
exclude_dirs = ''' 0 ne -ne
a b c d e f g h
'''

start_path = '.'
if not size_only:
    target = sys.argv[1]
    assert target

exclude_dirs = set( exclude_dirs.split() )

invalids = '?*:\\'      #fat

# filedir/eventimestamp.py
#on FAT or FAT32 file systems, st_mtime has 2-second resolution, and st_atime has only 1-day resolution.
#so odd times will always appear newer than the FAT-copy
#hence: make them all even
def time_even( f):
    st = os.stat( f, follow_symlinks= True)
    time = st.st_mtime or st.st_ctime
    time = 2 * (time // 2)
    return time
time = time_even

cwd = os.getcwd()
sz_all = 0
ndirs = 0
listmarked = []
for path,dirs,files in os.walk( start_path, followlinks= False):
    dirs.sort()
    pp = path.split( '/')
    if exclude_dirs.intersection( pp): continue
    if listmark in files: listmarked.append( path)
    if marker_file not in files and marker_dir != pp[-1]: continue
    files = [ f for f in files if f.endswith( '.mp3') ]
    if not files:
        print( '?? empty:', path)
        continue
    files.sort()

    ndirs +=1
    if not size_only:
        if show_paths: print( path)
        plevels = [ p for p in pp
                        if not p.startswith( 'mp3')     #XXX ? in mp34 mp3s mp36
                        ]

        lastlevel = ''
        if not tlf:
            for nlevels2list in range( len( plevels)):
                if '/'.join( plevels[:-nlevels2list or None]) in listmarked:
                    break
            assert nlevels2list     # хем списък хем съдържание.. не може ??
            if plevels[-1] == marker_dir:
                plevels.pop()               #skip it
                #if nlevels2list :#== 2:
                #    print( 22222222, nlevels2list, plevels)
                if 0 and plevels[-1] in 'mix'.split():  # razni разни ,razni ,разни
                    plevels.pop()
                if nlevels2list >  2:
                    lastlevel = plevels.pop()   #becomes prefix & skipped
                if 0 and plevels[-1] in 'mix'.split():  # razni разни ,razni ,разни
                    plevels.pop()
                #print( 22222243, nlevels2list, plevels)
            else:   #has marker_file
                if nlevels2list >= 2:
                    lastlevel = plevels.pop()   #becomes prefix & skipped

            ll = lastlevel or plevels[-1]
            if '--' in ll and '--+' not in ll:
                if not lastlevel: lastlevel = plevels.pop()
                pl, lastlevel = lastlevel.rsplit('--',1)
                plevels.append( pl)

            if show_levels: print( nlevels2list, [*plevels, lastlevel])

        np = join( target, *plevels)
        for c in invalids:
            np = np.replace( c, '_')
        if not fake and not exists( np):
            os.makedirs( np, exist_ok= True)
        npath = np
        if lastlevel: np = join( np, lastlevel)     #path + lastlevel-as-prefix

    sz4path = 0
    for f in files:
        fp = join( path, f)
        if size_only:
            sz = getsize( fp )
            if show_files: print( sz, fp)
            sz4path += sz
            continue

        if tlf:
            nfp = join( np, f)
        else:
            if f == 'a.mp3' and len(files) == 1:    #A
                nfp = np + '.mp3'
            elif lastlevel or flat_singles and all( len(fn)==5 for fn in files ):
                #+ #B,C #[a-z].mp3
                nfp = np + '-' + f
            else:
                nfp = join( np, f)  #D,E
        #TODO os.rmdir( npath) if unneeded

        for c in invalids:
            nfp = nfp.replace( c, '_')
        if exists( nfp):
            otime = time( fp)
            ntime = time( nfp)
            if show_exists: print( 'exist', nfp, otime, ntime)
            if otime <= ntime:
                continue
        if show_files:
            print( 'link:' if symlink else 'copy:', fp, '\n '+' '*10,
                #nfp
                ' / '.join( nfp.split('/')[ 5:]) ,
                #' / '.join( nfp.split('/')[ -2:] )
                )    #yield
        if not fake:
            if symlink: os.symlink( realpath( join( cwd, fp)), nfp)
            elif hrdlink: os.link( realpath( join( cwd, fp)), nfp)
            else: shutil.copy2( fp, nfp, follow_symlinks= True)
    if size_only and show_paths: print( sz4path, path)
    sz_all += sz4path

if size_only: print( f'{sz_all:,}')
if size_only: print( f'{ndirs=}')

# vim:ts=4:sw=4:expandtab
