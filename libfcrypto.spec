#
# Conditional build:
%bcond_without	python3		# CPython 3.x module

# see m4/${libname}.m4 />= for required version of particular library
%define		libcerror_ver	20120425
Summary:	Library to support encryption formats
Summary(pl.UTF-8):	Biblioteka obsługująca formaty szyfrowania
Name:		libfcrypto
Version:	20260521
Release:	1
License:	LGPL v3+
Group:		Libraries
#Source0Download: https://github.com/libyal/libfcrypto/releases
Source0:	https://github.com/libyal/libfcrypto/releases/download/%{version}/%{name}-alpha-%{version}.tar.gz
# Source0-md5:	81fe7c6af73c7645a6096a21b18b422b
URL:		https://github.com/libyal/libfcrypto/
BuildRequires:	autoconf >= 2.71
BuildRequires:	automake >= 1.6
BuildRequires:	gettext-tools >= 0.21
BuildRequires:	libcerror-devel >= %{libcerror_ver}
BuildRequires:	libtool >= 2:2
BuildRequires:	pkgconfig
%{?with_python3:BuildRequires:	python3-devel >= 1:3.10}
BuildRequires:	rpm-pythonprov
Requires:	libcerror%{?_isa} >= %{libcerror_ver}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
libfcrypto is a library for encryption formats.

%description -l pl.UTF-8
libfcrypto to biblioteka formatów szyfrowania.

%package devel
Summary:	Header files for libfcrypto library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libfcrypto
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libcerror-devel%{?_isa} >= %{libcerror_ver}

%description devel
Header files for libfcrypto library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libfcrypto.

%package static
Summary:	Static libfcrypto library
Summary(pl.UTF-8):	Statyczna biblioteka libfcrypto
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static libfcrypto library.

%description static -l pl.UTF-8
Statyczna biblioteka libfcrypto.

%package -n python3-pyfcrypto
Summary:	Python 3 interface to libfcrypto
Summary(pl.UTF-8):	Interfejs Pythona 3 do libfcrypto
Group:		Libraries/Python
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description -n python3-pyfcrypto
Python 3 interface to libfcrypto.

%description -n python3-pyfcrypto -l pl.UTF-8
Interfejs Pythona 3 do libfcrypto.

%prep
%setup -q

%build
%{__gettextize}
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	PYTHON=%{__python3} \
	PYTHON_VERSION=3 \
	%{?with_python3:--enable-python}

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libfcrypto.la

%if %{with python3}
%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/pyfcrypto.{la,a}
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README
%{_libdir}/libfcrypto.so.*.*.*
%ghost %{_libdir}/libfcrypto.so.1

%files devel
%defattr(644,root,root,755)
%{_libdir}/libfcrypto.so
%{_includedir}/libfcrypto
%{_includedir}/libfcrypto.h
%{_pkgconfigdir}/libfcrypto.pc
%{_mandir}/man3/libfcrypto.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libfcrypto.a

%if %{with python3}
%files -n python3-pyfcrypto
%defattr(644,root,root,755)
%{py3_sitedir}/pyfcrypto.so
%endif
