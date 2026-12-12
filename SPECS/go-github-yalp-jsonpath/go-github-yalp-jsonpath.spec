# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           jsonpath
%define go_import_path  github.com/yalp/jsonpath
%define commit_id       5cc68e5049a040829faef3a44c00ec4332f6dec7

Name:           go-github-yalp-jsonpath
Version:        0+git20180802.5cc68e5
Release:        %autorelease
Summary:        Implements Stefan Goener's JSONPath http://goessner.net/articles/JsonPath/ A jsonpath applies to any JSON decoded data using interface{} when decoded with encoding/json (http://golang.org/pkg/encoding/json/) : var bookstore interface{} err := json.Unmarshal(data, &bookstore) authors, err := jsonpath.Read(bookstore, "$..authors") A jsonpath expression can be prepared to be reused multiple times : allAuthors, err := jsonpath.Prepare("$..authors") ..
License:        BSD-3-Clause
URL:            https://github.com/yalp/jsonpath
#!RemoteAsset:  sha256:e59fee38a45c9f5d79f8cce24fa5585ff3e25e486d52203a39d8b3b8c54b39f9
Source0:        https://github.com/yalp/jsonpath/archive/5cc68e5049a0.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
This was mostly an experiment to learn go and test using closures to
interpret a JSON path. You should use
(https://github.com/PaesslerAG/jsonpath) instead.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
