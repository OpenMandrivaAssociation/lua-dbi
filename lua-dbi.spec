%global luaver %(lua -e 'print(_VERSION)' | cut -d ' ' -f 2)
%global lualibdir %{_libdir}/lua/%{luaver}
%global luapkgdir %{_datadir}/lua/%{luaver}

Summary:	Database connectivity for the Lua programming language
Name:		lua-dbi
Version:	0.7.5
Release:	1
License:	MIT
Group:		Development/Other
URL:		https://github.com/mwild1/luadbi
Source0:	https://github.com/mwild1/luadbi/archive/refs/tags/v%{version}.tar.gz#/luadbi-%{version}.tar.gz

BuildRequires:	make
BuildRequires:	lua
BuildRequires:	pkgconfig(lua) >= 5.4
BuildRequires:	pkgconfig(libmariadb)
BuildRequires:	pkgconfig(libpq)
BuildRequires:	pkgconfig(sqlite3)
Requires:	lua

%description
LuaDBI is a simple interface from Lua to a DBMS. This package supports
MySQL, SQLite and PostgreSQL. You can execute arbitrary SQL statements
and retrieve results in a row-by-row cursor fashion.

%package sqlite
Summary:	SQLite database connectivity for the Lua programming language
Group:		Development/Other
Requires:	%{name} = %{EVRD}

%description sqlite
LuaDBI driver for SQLite databases.

%package mysql
Summary:	MySQL database connectivity for the Lua programming language
Group:		Development/Other
Requires:	%{name} = %{EVRD}

%description mysql
LuaDBI driver for MySQL and MariaDB databases.

%package postgresql
Summary:	PostgreSQL database connectivity for the Lua programming language
Group:		Development/Other
Requires:	%{name} = %{EVRD}

%description postgresql
LuaDBI driver for PostgreSQL databases.

%prep
%autosetup -n luadbi-%{version}

%build
mkdir -p build
# Upstream looks for headers in /usr/include/lua5.4. Cooker installs them in /usr/include.
%make_build mysql psql sqlite3 \
	LUA_V=%{luaver} \
	LUA_INC="" \
	CFLAGS="%{optflags} -fPIC"

%install
# The Makefile has no "install" target, and %make_install always requests one.
%{__make} install_mysql install_psql install_sqlite3 \
	DESTDIR=%{buildroot} \
	INSTALL="%{__install} -p" \
	LUA_V=%{luaver} \
	LUA_LDIR=%{luapkgdir} \
	LUA_CDIR=%{lualibdir} \
	LUA_INC=""

%files
%doc README.md COPYING
%dir %{lualibdir}/dbd
%{luapkgdir}/DBI.lua

%files sqlite
%{lualibdir}/dbd/sqlite3.so

%files mysql
%{lualibdir}/dbd/mysql.so

%files postgresql
%{lualibdir}/dbd/postgresql.so
