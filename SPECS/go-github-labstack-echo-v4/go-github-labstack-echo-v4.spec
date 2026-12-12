# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           echo
%define go_import_path  github.com/labstack/echo/v4

Name:           go-github-labstack-echo-v4
Version:        4.16.6
Release:        %autorelease
Summary:        Implements high performance, minimalist Go web framework
License:        MIT
URL:            https://github.com/labstack/echo
#!RemoteAsset:  sha256:784dd2759219546226cf85066e4d8f2e54f642a8031c4c060deff74f6afa1d67
Source0:        https://github.com/labstack/echo/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  tzdata
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/labstack/gommon)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/valyala/fasttemplate)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/time)

Requires:       go(github.com/labstack/gommon)
Requires:       go(github.com/valyala/fasttemplate)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/time)

%description
High performance, extensible, minimalist Go web framework.Echo v4
maintenance linev4 API reference ·
  Upgrade to v5 ·
  Website (v5) ·
  Discussions ·
  Commercial support
About

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
