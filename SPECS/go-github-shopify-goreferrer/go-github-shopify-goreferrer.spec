# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goreferrer
%define go_import_path  github.com/Shopify/goreferrer
%define commit_id       88c1d9a79b05f65bec91b7f7ee82813283d3fe61

Name:           go-github-shopify-goreferrer
Version:        0+git20250617.88c1d9a
Release:        %autorelease
Summary:        ⚠️ NOTE: This project is not maintained and will not receive any updates or compatibility fixes for future versions of Go ⚠️
License:        MIT
URL:            https://github.com/Shopify/goreferrer
#!RemoteAsset:  sha256:2c9a1102f40c98bc15388b1267c3cb3be16f5b68c7a1732dd08eb14eb3786248
Source0:        https://github.com/Shopify/goreferrer/archive/88c1d9a79b05.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/net)

Requires:       go(golang.org/x/net)

%description
**⚠️ NOTE: This project is not maintained and will not receive any
updates or compatibility fixes for future versions of Go ⚠️**

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
