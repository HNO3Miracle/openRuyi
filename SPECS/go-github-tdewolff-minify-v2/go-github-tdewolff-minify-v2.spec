# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           minify
%define go_import_path  github.com/tdewolff/minify/v2

Name:           go-github-tdewolff-minify-v2
Version:        2.25.0
Release:        %autorelease
Summary:        Relates MIME type to minifiers
License:        MIT
URL:            https://github.com/tdewolff/minify
#!RemoteAsset:  sha256:aa66127cd3dbc6cdda731ef7b39533671b0ef346631ddbf33ba6b56eea527088
Source0:        https://github.com/tdewolff/minify/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/djherbis/atime)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/tdewolff/argp)
BuildRequires:  go(github.com/tdewolff/parse/v2)
BuildRequires:  go(github.com/tdewolff/test)

Requires:       go(github.com/djherbis/atime)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/tdewolff/argp)
Requires:       go(github.com/tdewolff/parse/v2)

%description
Minify  [Image: API reference] (https://img.shields.io/badge/godoc-
reference-5272B4)
(https://pkg.go.dev/github.com/tdewolff/minify/v2?tab=doc) [Image: Go
Report Card] (https://goreportcard.com/badge/github.com/tdewolff/minify)
(https://goreportcard.com/report/github.com/tdewolff/minify) [Image:
codecov]
(https://codecov.io/gh/tdewolff/minify/branch/master/graph/badge.
svg?token=Cr7r2EKPj2)
(https://codecov.io/gh/tdewolff/minify)

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
