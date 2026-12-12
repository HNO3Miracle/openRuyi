# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gommon
%define go_import_path  github.com/labstack/gommon

Name:           go-github-labstack-gommon
Version:        0.5.0
Release:        %autorelease
Summary:        Common packages for Go
License:        MIT
URL:            https://github.com/labstack/gommon
#!RemoteAsset:  sha256:0f9c478eb547fd7ca3ddf2e3b153365376317d38b24d99c20773c8c18a7f1d61
Source0:        https://github.com/labstack/gommon/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/valyala/fasttemplate)

Requires:       go(github.com/mattn/go-colorable)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/valyala/fasttemplate)

%description
Gommon [Image: GoDoc] (http://img.shields.io/badge/go-documentation-
blue.svg?style=flat-square) (http://godoc.org/github.
com/labstack/gommon)
[Image: Coverage Status]
(http://img.shields.io/coveralls/labstack/gommon.svg?style=flat-square)
(https://coveralls.io/r/labstack/gommon)

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
