# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fasttemplate
%define go_import_path  github.com/valyala/fasttemplate

Name:           go-github-valyala-fasttemplate
Version:        1.2.2
Release:        %autorelease
Summary:        Implements simple and fast template library
License:        MIT
URL:            https://github.com/valyala/fasttemplate
#!RemoteAsset:  sha256:9210b8ffcb69978f09681092db88be1eb4085f1b68d432ec8a099eab7c074c26
Source0:        https://github.com/valyala/fasttemplate/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/valyala/bytebufferpool)

Requires:       go(github.com/valyala/bytebufferpool)

%description
Fasttemplate performs only a single task - it substitutes template
placeholders with user-defined values. At high speed :)

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
