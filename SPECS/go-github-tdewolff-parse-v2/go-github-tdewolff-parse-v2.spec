# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           parse
%define go_import_path  github.com/tdewolff/parse/v2

Name:           go-github-tdewolff-parse-v2
Version:        2.25.0
Release:        %autorelease
Summary:        Contains a collection of parsers for various formats in its subpackages
License:        MIT
URL:            https://github.com/tdewolff/parse
#!RemoteAsset:  sha256:eefcb1017baa194caad1e45b12b9756c8b491960ff27c23ffce918eb53545c35
Source0:        https://github.com/tdewolff/parse/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/tdewolff/test)

%description
Parse [Image: API reference] (https://img.shields.io/badge/godoc-
reference-5272B4)
(https://pkg.go.dev/github.com/tdewolff/parse/v2?tab=doc) [Image: Go
Report Card] (https://goreportcard.com/badge/github.com/tdewolff/parse)
(https://goreportcard.com/report/github.com/tdewolff/parse) [Image:
Coverage Status]
(https://coveralls.io/repos/github/tdewolff/parse/badge.
svg?branch=master)
(https://coveralls.io/github/tdewolff/parse?branch=master) [Image:
Donate] (https://img.shields.io/badge/patreon-donate-DFB317)
(https://www.patreon.com/tdewolff)

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
