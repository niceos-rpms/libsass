Name:           libsass
Version:        3.6.6
Release:        1%{?dist}

Summary:        C/C++ port of the Sass CSS precompiler
Summary(ru):    C/C++ реализация CSS-препроцессора Sass

# RU: src/ast.hpp, src/utf8* под лицензией BSL-1.0.
# EN: src/ast.hpp and src/utf8* are licensed under BSL-1.0.
License:        MIT AND BSL-1.0
URL:            https://sass-lang.com/libsass
Source0:        https://github.com/sass/libsass/archive/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%global soname_version 1

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc-c++
BuildRequires:  libtool
BuildRequires:  make

%description
Libsass is a C/C++ port of the Sass CSS precompiler. The original version was
written in Ruby, but this version is designed for efficiency and portability.

Libsass is a library intended to be embedded into other applications.

%description -l ru
Libsass — это реализация CSS-препроцессора Sass на C/C++, ориентированная
на производительность и переносимость. Библиотека предназначена для встраивания
в другие приложения.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки с %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Development headers and libraries for building applications that use libsass.

%description -l ru -n %{name}-devel
Заголовочные файлы и библиотеки для разработки приложений, использующих libsass.

%prep
%autosetup
export LIBSASS_VERSION=%{version}
autoreconf -fiv

%build
%configure --disable-static
%make_build

%install
%make_install

# RU: Удаляем libtool-артефакты.
# EN: Remove libtool artifacts.
find %{buildroot} -type f -name '*.la' -delete

%{_fixperms} %{buildroot}/*

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc Readme.md SECURITY.md
%{_libdir}/libsass.so.%{soname_version}{,.*}

%files devel
%{_includedir}/sass.h
%{_includedir}/sass2scss.h
%{_includedir}/sass/
%{_libdir}/libsass.so
%{_libdir}/pkgconfig/libsass.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 3.6.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
