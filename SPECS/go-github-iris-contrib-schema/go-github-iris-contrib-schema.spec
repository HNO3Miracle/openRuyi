# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           schema
%define go_import_path  github.com/iris-contrib/schema
# The only test imports github.com/kataras/iris/v12, which itself requires
# this package.
%define go_test_exclude %{go_import_path}

Name:           go-github-iris-contrib-schema
Version:        0.0.6
Release:        %autorelease
Summary:        Fills a struct with form values for Go (fork of gorilla/schema)
License:        BSD-3-Clause
URL:            https://github.com/iris-contrib/schema
#!RemoteAsset:  sha256:e4a6ce7fed28b06f9f54b89f602c85f553984d0336cc20d15b34da7295a5d07f
Source0:        https://github.com/iris-contrib/schema/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Package schema fills a struct with form values. It is a fork of gorilla/schema
with package-level default decoders and support for more than one struct field
tag, as used by Iris.

%files
%doc README.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
