Name:           tpm2-openssl
Version:        1.3.0
Release:        %autorelease
Summary:        Provider for integration of TPM 2.0 to OpenSSL 3.x

License:        BSD-3-Clause
URL:            https://github.com/tpm2-software/tpm2-openssl
VCS:            git:%{url}
Source0:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.gz
Source1:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.gz.asc
# PGP key B7201FE8031B07AF11F5423C6329CFCB6BE6FD76
Source2:        https://keyserver.ubuntu.com/pks/lookup?op=get&search=0xb7201fe8031b07af11f5423c6329cfcb6be6fd76#/petr.gotthard.asc

BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  libtool
BuildRequires:  autoconf-archive
BuildRequires:  openssl-devel
BuildRequires:  gnupg2
BuildRequires:  tpm2-tss-devel
Requires:       openssl-libs%{?_isa}

%description
Makes the TPM 2.0 accessible via the standard OpenSSL API and command-line
tools, so one can add TPM support to (almost) any OpenSSL 3.x based application.


%prep
%{gpgverify} --keyring='%{SOURCE2}' --signature='%{SOURCE1}' --data='%{SOURCE0}'
%autosetup


%build
autoreconf -fi
%configure --disable-static
%make_build


%install
%make_install
find $RPM_BUILD_ROOT -name '*.la' -exec rm -f {} ';'


%files
%license LICENSE
%doc README.md
%{_libdir}/ossl-modules/*.so


%changelog
%autochangelog
