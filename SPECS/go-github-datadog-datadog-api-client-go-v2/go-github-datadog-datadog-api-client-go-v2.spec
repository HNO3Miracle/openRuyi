# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           datadog-api-client-go
%define go_import_path  github.com/DataDog/datadog-api-client-go/v2
# Generated example directories contain multiple standalone main programs.
%define go_test_exclude_glob %{go_import_path}/examples*

Name:           go-github-datadog-datadog-api-client-go-v2
Version:        2.64.0
Release:        %autorelease
Summary:        Datadog API client for Go
License:        Apache-2.0
URL:            https://github.com/DataDog/datadog-api-client-go
#!RemoteAsset:  sha256:248c06fd286a5bd0cc9410492eb38a8fc9972e4fd6cd092ed9c56d9ad99d92ff
Source0:        https://github.com/DataDog/datadog-api-client-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/DataDog/zstd)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(golang.org/x/oauth2)

Requires:       go(github.com/DataDog/zstd)
Requires:       go(github.com/google/uuid)
Requires:       go(golang.org/x/oauth2)

%description
This package provides the generated Go clients and shared types for Datadog
API v1 and v2 endpoints.

%prep -a
# Separate Go modules with their own versions; they are not packaged here.
rm -rf tests

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
