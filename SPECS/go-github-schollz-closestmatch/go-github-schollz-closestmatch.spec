# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           closestmatch
%define go_import_path  github.com/schollz/closestmatch

Name:           go-github-schollz-closestmatch
Version:        2.1.0
Release:        %autorelease
Summary:        Fuzzy string matching by bag-of-words comparison
License:        MIT
URL:            https://github.com/schollz/closestmatch
#!RemoteAsset:  sha256:8539721275d6785b0d83b794a8adafbeca902fb25914aebf5b45222ceb2c33ad
Source0:        https://github.com/schollz/closestmatch/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects upstream code and tests.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros >= 0.3

%description
closestmatch is a simple and fast Go library for fuzzy matching an input
string to a list of target strings, comparing bags of words.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
