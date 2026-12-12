# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           radix
%define go_import_path  github.com/mediocregopher/radix/v3
# The benchmarks need the unpackaged github.com/gomodule/redigo.
%define go_test_exclude %{go_import_path}/bench

Name:           go-github-mediocregopher-radix-v3
Version:        3.8.1
Release:        %autorelease
Summary:        Implements all functionality needed to work with redis and all things related to it, including redis cluster, pubsub, sentinel, scanning, lua scripting, and more
License:        MIT
URL:            https://github.com/mediocregopher/radix
#!RemoteAsset:  sha256:c14a9c96bbdcbf6026dbd439042df9b1946969837a5f764c13f7e44907d9785d
Source0:        https://github.com/mediocregopher/radix/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# The tests need a running Redis server.
BuildOption(check):  -vet=off -run ^$

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/xerrors)

Requires:       go(golang.org/x/xerrors)

%description
Radix is a full-featured Redis (http://redis.io) client for Go. See the
reference links below for documentation and general usage examples.

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
