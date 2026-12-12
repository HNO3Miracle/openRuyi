# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           hpp
%define go_import_path  github.com/Joker/hpp

Name:           go-github-joker-hpp
Version:        1.0.0
Release:        %autorelease
Summary:        (github.com/Joker/hpp) is a HTML formatter for Go
License:        BSD-3-Clause
URL:            https://github.com/Joker/hpp
#!RemoteAsset:  sha256:b876fe90bcff0091e42008271d21afc2ee958a6018386f1c533db2e30dd26946
Source0:        https://github.com/Joker/hpp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/net)

Requires:       go(golang.org/x/net)

%description
Package hpp (github.com/Joker/hpp) is a HTML formatter for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
