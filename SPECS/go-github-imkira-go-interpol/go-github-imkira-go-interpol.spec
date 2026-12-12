# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-interpol
%define go_import_path  github.com/imkira/go-interpol

Name:           go-github-imkira-go-interpol
Version:        1.1.0
Release:        %autorelease
Summary:        Provides utility functions for doing format-string like string interpolation using named parameters
License:        MIT
URL:            https://github.com/imkira/go-interpol
#!RemoteAsset:  sha256:701ec611194672c1e7c91f9bf328ddb5d11ac562040ab6c2234cd09a3989dc27
Source0:        https://github.com/imkira/go-interpol/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
interpol is a Go (http://golang.org) package for doing format-string
like
string interpolation using named parameters.

# The examples are separate programs that share one directory.
%prep -a
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
