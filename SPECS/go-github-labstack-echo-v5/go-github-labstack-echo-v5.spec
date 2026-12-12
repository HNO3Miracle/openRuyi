# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           echo
%define go_import_path  github.com/labstack/echo/v5

Name:           go-github-labstack-echo-v5
Version:        5.4.7
Release:        %autorelease
Summary:        Implements high performance, minimalist Go web framework
License:        MIT
URL:            https://github.com/labstack/echo
#!RemoteAsset:  sha256:c6c49b16a042ddd4ac25b774697fd93e5a36aec72d921b8d34d4fe69aa47354f
Source0:        https://github.com/labstack/echo/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  tzdata
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/time)

Requires:       go(golang.org/x/time)

%description
High performance, extensible, minimalist Go web framework.Website ·
  Quick start ·
  Middleware ·
  API reference ·
  Discussions ·
  Echo Pro ·
  Commercial support
About

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
