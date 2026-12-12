# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sitemap
%define go_import_path  github.com/kataras/sitemap

Name:           go-github-kataras-sitemap
Version:        0.0.6
Release:        %autorelease
Summary:        Implements the Sitemap Protocol
License:        MIT
URL:            https://github.com/kataras/sitemap
#!RemoteAsset:  sha256:e06957bfdfacad2914b4d079419a9f76ff5dc72fa0b3e9e90262d8714821c20a
Source0:        https://github.com/kataras/sitemap/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Sitemap Protocol (https://www.sitemaps.org/protocol.html) implementation
for Go. Automatically handles Sitemap index files
(https://www.sitemaps.org/protocol.html#index) "/sitemap.xml".

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
