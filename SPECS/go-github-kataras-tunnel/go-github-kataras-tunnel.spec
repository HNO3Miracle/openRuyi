# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tunnel
%define go_import_path  github.com/kataras/tunnel

Name:           go-github-kataras-tunnel
Version:        0.0.4
Release:        %autorelease
Summary:        Public URLs for exposing your local web server using ngrok's API
License:        MIT
URL:            https://github.com/kataras/tunnel
#!RemoteAsset:  sha256:36651cf9128f3f3999e2c033fa3bcb40077caad98d920d9f3a73bf97e9cb4182
Source0:        https://github.com/kataras/tunnel/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Public URLs for exposing your local web server using ngrok's API
(https://ngrok.com/).

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
