Name:           base-os
Version:        1.0
Release:        %(date "+%s")%{?dist}
Summary:        Base operating system virtual package providing /bin/sh and core OS tools

License:        Apache-2.0
BuildArch:      noarch

Provides: /bin/[
Provides: /bin/alias
Provides: /bin/amblist
Provides: /bin/asa
Provides: /bin/at
Provides: /bin/awk
Provides: /bin/banner
Provides: /bin/basename
Provides: /bin/batch
Provides: /bin/bc
Provides: /bin/bg
Provides: /bin/bpxmtext
Provides: /bin/bpxtrace
Provides: /bin/bpxwrtso
Provides: /bin/cal
Provides: /bin/calendar
Provides: /bin/cancel
Provides: /bin/captoinfo
Provides: /bin/cat
Provides: /bin/cd
Provides: /bin/ceatool
Provides: /bin/ceebldtx
Provides: /bin/chaudit
Provides: /bin/chcp
Provides: /bin/chgrp
Provides: /bin/chlabel
Provides: /bin/chmod
Provides: /bin/chown
Provides: /bin/chtag
Provides: /bin/cksum
Provides: /bin/clear
Provides: /bin/cmp
Provides: /bin/col
Provides: /bin/comm
Provides: /bin/command
Provides: /bin/compress
Provides: /bin/cp
Provides: /bin/cpio
Provides: /bin/crontab
Provides: /bin/csplit
Provides: /bin/cu
Provides: /bin/cut
Provides: /bin/date
Provides: /bin/dd
Provides: /bin/df
Provides: /bin/diff
Provides: /bin/dircmp
Provides: /bin/dirname
Provides: /bin/dspmsg
Provides: /bin/du
Provides: /bin/echo
Provides: /bin/ed
Provides: /bin/edcmtext
Provides: /bin/egrep
Provides: /bin/env
Provides: /bin/ex
Provides: /bin/expand
Provides: /bin/expr
Provides: /bin/extattr
Provides: /bin/false
Provides: /bin/fc
Provides: /bin/fg
Provides: /bin/fgrep
Provides: /bin/file
Provides: /bin/find
Provides: /bin/flock
Provides: /bin/fold
Provides: /bin/fomfuish
Provides: /bin/fomtlinc
Provides: /bin/fomtlinp
Provides: /bin/fomtlout
Provides: /bin/fuser
Provides: /bin/gencat
Provides: /bin/getconf
Provides: /bin/getfacl
Provides: /bin/getopts
Provides: /bin/grep
Provides: /bin/hash
Provides: /bin/head
Provides: /bin/iconv
Provides: /bin/id
Provides: /bin/iden
Provides: /bin/infocmp
Provides: /bin/ipcrm
Provides: /bin/ipcs
Provides: /bin/jobs
Provides: /bin/join
Provides: /bin/kill
Provides: /bin/line
Provides: /bin/link
Provides: /bin/ln
Provides: /bin/locale
Provides: /bin/localedef
Provides: /bin/localedef64
Provides: /bin/logger
Provides: /bin/login
Provides: /bin/logname
Provides: /bin/lp
Provides: /bin/lpstat
Provides: /bin/ls
Provides: /bin/lsns
Provides: /bin/mail
Provides: /bin/mailx
Provides: /bin/man
Provides: /bin/mcp
Provides: /bin/mcpgath
Provides: /bin/mcpscat
Provides: /bin/md5
Provides: /bin/mesg
Provides: /bin/mkcatdefs
Provides: /bin/mkdir
Provides: /bin/mkfifo
Provides: /bin/more
Provides: /bin/mv
Provides: /bin/newgrp
Provides: /bin/nice
Provides: /bin/nl
Provides: /bin/nohup
Provides: /bin/nsenter
Provides: /bin/obrowse
Provides: /bin/od
Provides: /bin/oedit
Provides: /bin/oview
Provides: /bin/pack
Provides: /bin/passwd
Provides: /bin/paste
Provides: /bin/patch
Provides: /bin/pathchk
Provides: /bin/pax
Provides: /bin/pcat
Provides: /bin/pedb
Provides: /bin/pg
Provides: /bin/pmarray
Provides: /bin/pmd
Provides: /bin/poe
Provides: /bin/poekill
Provides: /bin/pr
Provides: /bin/printenv
Provides: /bin/printf
Provides: /bin/ps
Provides: /bin/pwd
Provides: /bin/read
Provides: /bin/readlink
Provides: /bin/renice
Provides: /bin/rm
Provides: /bin/rmail
Provides: /bin/rmd160
Provides: /bin/rmdir
Provides: /bin/runcat
Provides: /bin/scp
Provides: /bin/script
Provides: /bin/sed
Provides: /bin/setfacl
Provides: /bin/sftp
Provides: /bin/sh
Provides: /bin/sha1
Provides: /bin/sha224
Provides: /bin/sha256
Provides: /bin/sha384
Provides: /bin/sha512
Provides: /bin/shlock
Provides: /bin/sleep
Provides: /bin/sort
Provides: /bin/spell
Provides: /bin/split
Provides: /bin/ssh
Provides: /bin/ssh-add
Provides: /bin/ssh-agent
Provides: /bin/ssh-keygen
Provides: /bin/ssh-keyscan
Provides: /bin/ssh-proxyc
Provides: /bin/strings
Provides: /bin/stty
Provides: /bin/su
Provides: /bin/submit
Provides: /bin/sum
Provides: /bin/sysvar
Provides: /bin/tabs
Provides: /bin/tail
Provides: /bin/talk
Provides: /bin/tar
Provides: /bin/tcsh
Provides: /bin/tee
Provides: /bin/test
Provides: /bin/tic
Provides: /bin/time
Provides: /bin/touch
Provides: /bin/tput
Provides: /bin/tr
Provides: /bin/true
Provides: /bin/tso
Provides: /bin/tsocmd
Provides: /bin/tsort
Provides: /bin/tty
Provides: /bin/type
Provides: /bin/uconvdef
Provides: /bin/ulimit
Provides: /bin/umask
Provides: /bin/unalias
Provides: /bin/uname
Provides: /bin/uncompress
Provides: /bin/unexpand
Provides: /bin/uniq
Provides: /bin/unlink
Provides: /bin/unpack
Provides: /bin/unshare
Provides: /bin/uptime
Provides: /bin/uucp
Provides: /bin/uudecode
Provides: /bin/uuencode
Provides: /bin/uulog
Provides: /bin/uuname
Provides: /bin/uupick
Provides: /bin/uustat
Provides: /bin/uuto
Provides: /bin/uux
Provides: /bin/vi
Provides: /bin/wait
Provides: /bin/wall
Provides: /bin/wc
Provides: /bin/who
Provides: /bin/whoami
Provides: /bin/write
Provides: /bin/xargs
Provides: /bin/xsdosrg
Provides: /bin/zlsof
Provides: /bin/zsh
Provides: /usr/bin/env

%description
Base operating system package providing the POSIX shell (/bin/sh),
core filesystem utilities, and essential command-line tools required
to bootstrap a functional system environment.

%prep
# Nothing to prep — virtual package

%build
# Nothing to build — virtual package

%install
# Nothing to install — virtual package

%files
# No files — this is a virtual package

%changelog
* %(date "+%a %b %d %Y") Build System <build@example.com> - 1.0-1
- Initial release of base-os virtual package
