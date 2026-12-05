ROOT ?= ./
WILD ?= *
ROOTWILD=$(ROOT)$(WILD)

all: last
#	@echo i6c ? ren6v ? dt2mkv ? datev ? opt ? optjpg ? autorot ?autodate

PATH_NO_CURDIR = PATH=$${PATH\#.:} PATH=$${PATH/:.:/:}

BIN = $(dir $(MAKEFILE_LIST))

i3c 300: ren3
	$(MAKE) -f $(MAKEFILE_LIST) images
6 i6c 600: ren6
	$(MAKE) -f $(MAKEFILE_LIST) images v2d
p pana pan ipan lumix panasonic: renpana
	$(MAKE) -f $(MAKEFILE_LIST) images v2d
5 i530c 530 i53 53: ren530
	$(MAKE) -f $(MAKEFILE_LIST) images v2d
#i50c i50 50: ren50
#	$(MAKE) -f $(MAKEFILE_LIST) images
s son sony sony10 isx: rensonyx4
	$(MAKE) -f $(MAKEFILE_LIST) images v2d
a sonyava sony-ava isa: rensonyx4ava
	$(MAKE) -f $(MAKEFILE_LIST) images v2d
dji8 dji 8 osmo: rendji8
	$(MAKE) -f $(MAKEFILE_LIST) images v2d
7 r7 c7: ren7
	$(MAKE) -f $(MAKEFILE_LIST) images v2d

ALLJPG=$(ROOTWILD).[jJ][pP][gG]
ALLMVX=$(ROOTWILD).[mM][pPkKoO][4vV]*
ALLMP4=$(ROOTWILD).[mM][pP]4
ALL3GP=$(ROOTWILD).3[gG][pP]
ren3:
	rename.pl 'y/A-Z/a-z/+s/img_/i3c1/' $(ALLJPG)
ren6:
	rename.pl 'y/A-Z/a-z/+s/img_/i6c3/' $(ALLJPG) $(ROOTWILD)[cC][rR]2 $(ROOTWILD)ppm
	rename.pl 'y/A-Z/a-z/+s/mvi_/v6c3/' $(ROOTWILD)[mM][oO][vV]*
	#rename.pl 'y/A-Z/a-z/+s/img_9/i6c09/+s/img_/i6c1/' $(ALLJPG)
	#rename.pl 'y/A-Z/a-z/+s/mvi_9/v6c09/+s/mvi_/v6c1/' $(ROOTWILD)[mM][oO][vV]*
ren7:
	rename.py --lower --ignorecase 7J5A*
	rename.py 7j5a i7c0 $(ALLJPG) $(ROOTWILD)[cC][rR]2 $(ROOTWILD)ppm
	rename.py 7j5a v7c0 $(ROOTWILD)[mM][pP]4*
ren530:
	rename.pl 'y/A-Z/a-z/+s/img_/i53c0/' $(ALLJPG)
	rename.pl 'y/A-Z/a-z/+s/mvi_/v53c0/' $(ALLMVX)
#ren50:
#	rename.pl 'y/A-Z/a-z/+s/img_/i5c0/' $(ALLJPG)
#	rename.pl 'y/A-Z/a-z/+s/mvi_/v5c0/' $(ALLMVX)
renpana:
	rename.pl 'y/A-Z/a-z/+s/p1410/ipan22/' $(ALLJPG)
	rename.pl 'y/A-Z/a-z/+s/p1410/vpan22/' $(ALLMVX)
	rename.pl 'y/A-Z/a-z/+s/p1420/ipan23/' $(ALLJPG)
	rename.pl 'y/A-Z/a-z/+s/p1420/vpan23/' $(ALLMVX)
#N=s
#rennok:
#	rename.pl 'y/A-Z/a-z/+s/img_/in$N_/' $(ALLJPG)
#	rename.pl 'y/A-Z/a-z/+s/vid_/vn$N_/' $(ALL3GP)
#rennok4ava: N=a
#rennok4ava: rennok
#rensonyx1:
#	rename.pl 'y/A-Z/a-z/+s/dsc_/isx_/'  $(ALLJPG)
#	rename.pl 'y/A-Z/a-z/+s,/20,/isx_20,' $(ALLJPG)
#	rename.pl 'y/A-Z/a-z/+s,/20,/vsx_20,' $(ALLMVX)
S=y
rensonyx4:
	rename.pl 'y/A-Z/a-z/+s/dsc_/is$S_/'  $(ALLJPG)
	rename.pl 'y/A-Z/a-z/+s/mov_/vs$S_/'  $(ALLMVX)
rensonyx4ava: S=a
rensonyx4ava: rensonyx4

rendji rendji8:	#DJI_20230729110650_0010_D.LRF
	rename.pl 'y/A-Z/a-z/+s/dji_/dj8_/'  [dD][jJ][iI]*
	chmod -x dj8*
	rename.pl 'y/A-Z/a-z/+s/\.lrf/.1k.mp4/' $(ROOTWILD).[lL][rR][fF]
	rename.pl 'y/A-Z/a-z/+s/([^k]).mp4/\1.2k.mp4/' $(ROOTWILD).[mM][pP]4

INDEX ?= index.html
ix index: $(INDEX)
always:
%.html: always
	cd $(@D) ; shopt -s nullglob ; AUTOSIZE=1 ~/src/bin/foto/indexer.sh $(BEFORE)$(PREDI) ./*/ *.{mkv,avi,mp4,3gp,mov} *.jpg $(AFTER)$(SLED) > $(@F)
#	cd $(@D) ; pwd ; DIRS=`ls -1d ./*/| grep -v /del` ; shopt -s nullglob ; AUTOSIZE=1 ~/src/bin/foto/indexer.sh $(BEFORE)$(PREDI) $$DIRS *.{mkv,avi,mp4,3gp,mov} *.jpg $(AFTER)$(SLED) > $(@F)
autorot:
	jhead -autorot $(ROOTWILD).jpg
autodate:
	jhead -ft $(ROOTWILD).jpg
autodaterot autorotdate:
	jhead -autorot -ft $(ROOTWILD).jpg
jpgdati:
	find . -type d -exec sh -c 'jhead -ft "{}"/*jpg' \;

OPTs=$(wildcard $(ROOTWILD).jpg)
OPTes=$(wildcard $(ROOTWILD).jpeg)
OPTs1=$(wildcard $(ROOTWILD).JPG)

jpg2opt: $(OPTs:%.jpg=%.opt) $(OPTs1:%.JPG=%.opt) $(OPTes:%.jpeg=%.opt)
opt: jpg2opt
	$(MAKE) -f $(MAKEFILE_LIST) opt1jpg

%.opt: %.jpg
	jhead "$<" | grep -i progressive || jpegtran -optimize -progressive -copy all -outfile "$@" "$<"
%.opt: %.jpeg
	jhead "$<" | grep -i progressive || jpegtran -optimize -progressive -copy all -outfile "$@" "$<"
%.opt: %.JPG
	jhead "$<" | grep -i progressive || jpegtran -optimize -progressive -copy all -outfile "$@" "$<"

#	diff -q $@ $< && rm $@ || mv -f $@ $<

OPT2s=$(wildcard $(ROOTWILD).opt)
opt1jpg: $(OPT2s:%.opt=%.opt1)
opt2jpg: $(OPT2s:%.opt=%.opt2)
opt3jpg: $(OPT2s:%.opt=%.opt3)
%.opt1: %.opt
	mv -f $< $*.jpg
%.opt2: %.opt
	cp $< $*.jpg ; rm $<

opt3: $(OPTs:%.jpg=%.opt3)
%.opt3: %.jpg
	$(BIN)/jpgoptmz1.sh $<

#AUTOROT=1
2: $(OPTs:%.jpg=2/%.jpg)
2/%.jpg: %.jpg
	-$(BIN)/2small.sh $<

#AUTOROT=1
4: $(OPTs:%.jpg=4/%.jpg)
4/%.jpg: %.jpg
	-SCALE=4 $(BIN)/2small.sh $<

#SIZE?=1245x830
SIZE?=1536x1024
make_sz: $(OPTs:%.jpg=sz/%.jpg)
	jhead -autorot sz/*.jpg
sz/%.jpg: %.jpg
	$(BIN)/fit2print.py --size=$(SIZE),pixels --djpeg --exifcopy --cjpeg=88 --autooutpfx=sz/sz $<

optjpg:
	rename.pl 's/opt$$/jpg/' $(ROOTWILD).opt

renl: ICASE=i
renl:
	$(Jall4shell) | rename.py --lower --ignorecase -

images snimki ss ii img: renl
	$(MAKE) -f $(MAKEFILE_LIST) j2j DEPTH=$(DEPTH)
	$(MAKE) -f $(MAKEFILE_LIST) j2j_rename DEPTH=$(DEPTH)
	$(MAKE) -f $(MAKEFILE_LIST) autodaterot

ii9: DEPTH=19
ii9: ii

DTFMT = %Y.%m.%d-%H:%M

v6 6v v6c: ren6
	$(MAKE) -f $(MAKEFILE_LIST) mov2dt
	@echo ".mov -> .mkv ; maf dt2mkv !!"
rensnv:
	rename.pl 'y/A-Z/a-z/+s/vid_/vns_/' $(ROOTWILD)3[gG][pP]*

v2d v2dt v2date vid2dt mov2dt 3gp2dt:
	shopt -s nullglob ; $E $(BIN)/vdater.py --many $(ROOTWILD).mp4 $(ROOTWILD).3gp $(ROOTWILD).mov
dt2mkv d2v dt2v:
	-rename.py --overwrite 'mov.[.0-9]*.mkv' mkv $(ROOTWILD).mov.*.mkv
	-rename.py --overwrite '3gp.[.0-9]*.mkv' mkv $(ROOTWILD).3gp.*.mkv
	-rename.py --overwrite 'mp4.[.0-9]*.mkv' mkv $(ROOTWILD).mp4.*.mkv
	shopt -s nullglob ; $E $(BIN)/vdater.py --dateset --many $(ROOTWILD).mkv $(ROOTWILD).mp4 $(ROOTWILD).3gp $(ROOTWILD).mov
#mkv4dt:
#	shopt -s extglob nullglob ; for a in $(ROOTWILD).{mkv,mp4,3gp,mov}; do $E $(BIN)/vdater.py --dt $$a ; done
dt2avi:
	for a in $(ROOTWILD).dt  ; do $E $(BIN)/vdater.py $$a $${a%.dt}.avi ; done
avi4dt:
	for a in $(ROOTWILD).avi ; do $E $(BIN)/vdater.py $${a%.avi}.dt $$a ; done
movdate2dt:
	for a in $(ROOTWILD).mov ; do date -r $$a +$(DTFMT) > $$a.dt ; done
datev:
	for a in $(ROOTWILD).mov $(ROOTWILD).mp4 ; do touch -r $$a $$a*.mkv ; done

diffix:
	diff -btw index.html .. | perl -ne 'print if s/.*"(.*)".*/$$1 /' > ../rmm

view:
	qiv -s -m -i -f -d 1 *.jpg
%.ffmpeg.mkv: %.MOV
	ffmpeg -i $< -sameq $@
%.ffmpeg.mkv: %.mov
	ffmpeg -i $< -sameq $@

videodati dati dates:
	echo use: make dt2mkv
	# export TZ=EEST && for a in `find . -name \*.dt` ; do F=`dirname $$a`/`basename $$a .dt`.mkv ; test -e $$F && $$E touch -c -d `cat $$a` $$F $$a || echo $$F '??' ; done

#	find -name видео-всички -prune -o -name \*.[ma][kv][vi] -printf "%TY.%Tm.%Td-%TH:%TM %p\n"
#	#find . -name \*.mkv -print -exec date -r {} \;
optall:
	find . -type d -exec make -f $(MAKEFILE_LIST) opt -C {} \;

#png2jpg:
#	for a in $(ROOT)*.png; do echo "$$a" ; convert -quality 90 "$$a" "$$a.jpg" ; done
p2j png2jpg:
	find . -name \*.png -exec convert -quality 90 -verbose "{}" "{}.jpg" \;
%.png.jpg: %.png
	convert -quality 90 -verbose $< $@

ren-mkv-dt:
	$(PATH_NO_CURDIR) find . -name "*.mkv" -execdir rename.py --overwrite '\.[^/]*mkv$' '.mkv' {} +
	$(PATH_NO_CURDIR) find . -name "*.dt"  -execdir rename.py --overwrite '\.[^/]*dt$' '.dt' {} +
video-vse:
	find .. -regextype posix-extended -name skuka -prune -o -type f -iregex '.*\.(3gp|mkv|mp4|avi|mov)' -exec ln -sf {} . \;
#	find ../ -name skuka -prune -o -type f -a \( -name *.avi -o -name *.mkv -o -name *.3gp -o -name *.mp4 -o -name *.mov \) -exec ln -s {} . \;

LAST ?= 1
LAST_ONLY_FILENAME = | sed -E "s,(.*/)(.*),\2 \t: \1\2,"
last posledni:
#	@find . -name i3c\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name i6c\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name v6c\*.mkv $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name i53c\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name v53c\*.mkv $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name *ipan\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name vpan\*     $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name ina\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name vna\*.[3m][gk][pv] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name ins\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name vns\*.[3m][gk][pv] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name isx\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name vsx\*.[3m][gkp][pv4] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name isa\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name vsa\*.[3m][gkp][pv4] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name isy\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name vsy\*.[3m][gkp][pv4] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name dj8\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name dj8\*.m[kp][v4] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name dji\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
#	@find . -name dji\*.m[kp][v4] $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name i7c\*.jpg $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)
	@find . -name v7c\*.mkv $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)

last_args:
	@find . -name $(ARGS) $(LAST_ONLY_FILENAME) | sort | uniq | tail -$(LAST)


ifeq ($(_PNG2PNM),)
png2pnm:
	$(MAKE) -f $(MAKEFILE_LIST) _PNG2PNM=1 png2pnm
else
png2pnm: $(patsubst %.png,%.pnm,$(shell find $(ROOT) $(if $(DEPTH),-maxdepth $(DEPTH)) -name '$(WILD).png'))
endif
%.pnm: %.png
	png2pnm $< >$@

##recompress : level=medium max=95=default --method=ssim=default --accurate=no=default --subsampling=on=default
J2LEVEL=medium
J2Q=75
JARGS=
JOPTS=--quiet --accurate --no-copy
#--no-copy
Jsfx=r$(J2LEVEL)$(J2Q)
Jallsfx=jpg.r[lmhv]
DEPTH=1
JEXT=jpg
JNOLINKS = -o -type l -prune
Jall4shell = find $(ROOT) $(if $(DEPTH),-maxdepth $(DEPTH)) -name '*.$(Jallsfx)*' -prune $(JNOLINKS) -o -$(ICASE)name '$(WILD).$(JEXT)' -print
#no symlinks


ifeq ($(_J2J),)
j2j:
	$(MAKE) -f $(MAKEFILE_LIST) _J2J=1 j2j
else
j2j: $(patsubst %,%.$(Jsfx).jpg,$(shell $(Jall4shell)))
endif
%.$(Jsfx).jpg: % #.jpg
	-jpeg-recompress $(JOPTS) -q $(J2LEVEL)  $(if $(J2Q),--max $(J2Q)) $(if $(findstring .pnm,$<)$(findstring .ppm,$<),--ppm)  $(JARGS) "$<" "$@"
j2j_rename j2j_ren j2j-ren:
	$(PATH_NO_CURDIR) find $(ROOT) -name "*.$(Jsfx).jpg" -execdir rename.py --overwrite '\.jpg\.$(Jsfx)' '' {} +

j2j_do j2j_par j2j-par:
	$(Jall4shell) | parallel make -f $(MAKEFILE_LIST)  -C {//} "{/}.$(Jsfx).jpg"

jall:
	du -a -k | $(BIN)/du2sum.py kb

QIVIW=XLIB_SKIP_ARGB_VISUALS=1 qiv -l -s -m -i -f
jviw jview jqiv: WILD=*[0123456789][0123456789][0123456789]
jviw jview jqiv:
	for a in $(ROOTWILD).jpg ; do $(QIVIW) -d 1 $$a* ; done

find_cp find_and_cp:
	echo find _{FROMS} -name _{NAMEFILT} -exec cpmkdirs.sh {} _{TO} _{CPopts:--a}  \;
#2/|4/|2012/|izbor|избор
NOEXCLCOUNT = --noexcluded-count
fcdir cmp:
	fcdir.py -t $(NOEXCLCOUNT)  -x '/(sz/|index|del$$$(EXCLUDE))' $(ARGS0) $(ARGS) $(AA)
fc.: fcdir
fc.: ARGS0=.

HALF = /[234]/[^/]+$$|
apply apply-changes ap.:
	$(BIN)/apply-changes2.py --nosym -x '($(HALF)/index|opis|избор|izbor|_keeper|DICOM$(EXCL))' $(ARGS) $(AA) $(if $Y,-y)

_FIND_ALL_JPG = find . -name del -prune -o -name copy -prune -o -name \*.jpg -type f
FIND_ALL_JPG = $(_FIND_ALL_JPG) -print
FIND_ALL_JPG_EXECDIR_PWD = $(PATH_NO_CURDIR) $(_FIND_ALL_JPG) -execdir pwd {} +
#pwd args would be ignored
PARALLEL_MAKE_CWD = parallel make -f $(MAKEFILE_LIST) -C {}

_all:
	$(FIND_ALL_JPG_EXECDIR_PWD)


all_autorot all-autorot autorot-all:
	$(FIND_ALL_JPG_EXECDIR_PWD) | $(PARALLEL_MAKE_CWD) autorot
#	$(FIND_ALL_JPG_EXECDIR) jhead -autorot {} +
#	$(FIND_ALL_JPG_EXECDIR) bash -c "make -f $(MAKEFILE_LIST) autorot && false " {} +
all-ix all_ix all_index ix-all:
	$(FIND_ALL_JPG_EXECDIR_PWD) | $(PARALLEL_MAKE_CWD) ix
#	$(FIND_ALL_JPG_EXECDIR) bash -c "test -f index.html || make -f $(MAKEFILE_LIST) ix && false  " {} +

del-ix del_ix del_index ix-del delix:
	find . -name index.html -delete
all_autodate all-autodate autodate-all:
	$(FIND_ALL_JPG_EXECDIR_PWD) | $(PARALLEL_MAKE_CWD) autodate
all_d2v all_dt2v all-d2v all-dt2v:
	$(PATH_NO_CURDIR) find . -name \*.dt -execdir pwd {} + | $(PARALLEL_MAKE_CWD) d2v

find_sizes:
	#$(PATH_NO_CURDIR) find . -name i6\*.jpg -execdir bash -c "jhead -c {} | " +
	find . -name i6*.jpg -print0 | xargs -0 -n 100 jhead -c

vid-autorot:	#e.g. ARGS="-w 720"
	for a in $(ROOTWILD)$(EXT) ; do menc2hb "$$a" $(ARGS) ; done

HFLIP=0
vid-rot:		#e.g. EXT=sgp ROT=90
	for a in $(ROOTWILD)$(EXT) ; do menc2hb "$$a" --rotate="angle=$(ROT):hflip=$(HFLIP)" $(ARGS) ; done


OVER=
PFX=
SFX=
relink:	SYM=s
relink:		#for broken symlinks in .
	shopt -s nullglob ; for x in *.jpg *.mkv *.mp4; do \
		$(if $(OVER),,test ! -e "$$x" && echo "$$x" && ) name=$${x%%.???} && ext="$${x##*.}" && find /snimki/ -regex '/(del|copy)$$' -prune -o \
			-type f -name "$(_Ww)$${name$(if $(PFX),##*-)$(if $(SFX),%-*)}$(_Ww).$$ext" \
			-exec $E ln -$(SYM)fv {} "./$$x" \; ; done
#	shopt -s nullglob ; for x in *.jpg *.mkv; do find /snimki/ -name del -prune -o -name copy -prune -o -name [24] -prune -o -type f -name "$(_Ww)$$x" -exec ln -$(SYM)fv {} "./$$x" \; ; done
relink.wild: relink-wild
relink-wild: _Ww=*
relink-wild: relink	#search for *name

#www.*: виж ix , relink
#www.1:
#	за всички папки , съдържащи *jpg/*video , без del/ ,
#		а.сътвори съотв.папка под /www
#		б.съотв умалени копия на *jpg там
#		в.symlink *video там
#		г.махни излишното там
#		д.indexer там
# www.2: същото като www.1 освен
#		а.сътвори подпапка ./www
#		е.сътвори съотв.папка под /www
#		ж.symlink ./www/* към съотв.папка под /www

crw00xxx2date: #тези crw00467-00674 си нямат дата/време, трябва да е между 2004.05.(03-19) , напр. :
	find . -name crw* -type f -print | parallel touch -t 2004050'{= s/.*0(\d)(\d)(\d).*/$${1}1$${2}4$${3}/ =}' {}

#тези нямат номера, само дата/време : ./път/ейре/атлон/i6c_20140111-165303.jpg .. ./път/полет/истанбул/i6c_20140203-203111.jpg
#  м/у 2014.1.4=удома1/i6c06801.jpg и 2014.2.4=удома1/i6c0685x-20140204-105008.jpg , 2014.2.8=удома1/i6c06864.jpg
i6c_dated2num:
	python -c 'import sys; print( *( f"rename.py i6c. i6c{i:05d}- {f}" for i,f in zip( range( 6805, 7777), sys.stdin ) ))'

R ?= ./
idatetime idate itime idt:
	jhead -ni%y%m%d-%H%M%S--%f $R*.jpg

#touch -t YYYYMMDDHHMM ./*

NO234 = | grep -v '\.[234].jpg'
findall find-all:
	$(FIND_ALL_JPG) $(NO234)
count:
	$(FIND_ALL_JPG) $(NO234) | wc -l

find-links2snimki:
	cd /home && find . -path './share/snimki' -prune -o -name \*jpg -type l -print | parallel "test -e {} && echo -n OK: ; echo -n '{} :: ' ; realpath -Lm {}" | grep /snimki/

heic2jpg heic:
	parallel heif-convert --with-exif {} {}.jpg ::: *.heic

# vim:ts=4:sw=4:noexpandtab
