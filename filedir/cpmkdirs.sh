#!/bin/sh
## ./cpmkdirs-dstsrc.sh a/b/c  d/e/f  [options]  ->  create d/e/f/a/b/ , then  cp [options] a/b/c into d/e/f/a/b/c
## ./cpmkdirs-dst.sh    a/b/c  d/e/f  [options]  ->  create d/e/       , then  cp [options] a/b/c into d/e/f (f==c)

SRC="$1" && shift
#dst-src  #DSTSRC="$1/$SRC" && shift
#dst-only #DSTSRC="$1" && shift
DSTSRC="$1/$SRC" && shift

test ! -e "$DSTSRC" && mkdir -p "$DSTSRC" && rmdir "$DSTSRC"
set -x
cp "$@" "$SRC" "$DSTSRC"

# vim:ts=4:sw=4:expandtab
