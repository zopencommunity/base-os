Name:           base-os
Version:        1.0
Release:        1%{?dist}
Summary:        Base operating system virtual package providing /bin/sh and core OS tools

License:        Apache-2.0
BuildArch:      noarch

Provides:       /bin/sh
Provides:       base-os = %{version}-%{release}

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
