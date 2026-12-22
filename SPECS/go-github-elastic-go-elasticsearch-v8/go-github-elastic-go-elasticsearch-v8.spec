# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-elasticsearch
%define go_import_path  github.com/elastic/go-elasticsearch/v8

Name:           go-github-elastic-go-elasticsearch-v8
Version:        8.19.7
Release:        %autorelease
Summary:        Official Go client for Elasticsearch 8
License:        Apache-2.0
URL:            https://github.com/elastic/go-elasticsearch
#!RemoteAsset:  sha256:c619cb18fcb3f3dadcaed7f34b5dee21a6edd2c20f91dba561db330aca2bee6d
Source0:        https://github.com/elastic/go-elasticsearch/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep the disabled-drain test independent of net/http's small-body draining.
Patch2002:      2002-tests-exceed-HTTP-transport-drain-limit.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/elastic/elastic-transport-go/v8)
BuildRequires:  go(go.opentelemetry.io/otel)

Requires:       go(github.com/elastic/elastic-transport-go/v8)
Requires:       go(go.opentelemetry.io/otel)

%description
Go-elasticsearch is the official Go client for Elasticsearch. This package
provides the version 8 API.

%prep -a
# Separate Go modules with their own versions; they are not packaged here.
rm -rf esapi/test internal/build internal/testing

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
