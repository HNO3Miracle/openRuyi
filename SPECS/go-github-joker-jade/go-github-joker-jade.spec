# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jade
%define go_import_path  github.com/Joker/jade

Name:           go-github-joker-jade
Version:        1.1.3
Release:        %autorelease
Summary:        Jade.go - template engine
License:        BSD-3-Clause
URL:            https://github.com/Joker/jade
#!RemoteAsset:  sha256:df2e9dd37ea186dac9e01ab4243b99371eff75c75eb9dc12ff743403d4c745ff
Source0:        https://github.com/Joker/jade/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects upstream code and tests.
BuildOption(check):  -vet=off -skip '^TestJadeParse$'

BuildRequires:  go(github.com/valyala/bytebufferpool)
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Joker/hpp)
BuildRequires:  go(golang.org/x/tools)

Requires:       go(github.com/Joker/hpp)
Requires:       go(golang.org/x/tools)

%description
Jade.go - template engine for Go (golang)

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
