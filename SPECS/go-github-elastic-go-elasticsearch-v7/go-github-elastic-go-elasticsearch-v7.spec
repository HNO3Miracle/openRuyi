# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/elastic/go-elasticsearch

%global go_submodules %{expand:
github.com/elastic/go-elasticsearch/v7 7.17.10
}

Name:           go-github-elastic-go-elasticsearch-v7
Version:        7.17.10
Release:        %autorelease
Summary:        Official Go client for Elasticsearch 7
License:        Apache-2.0
URL:            https://github.com/elastic/go-elasticsearch
# Module: github.com/elastic/go-elasticsearch/v7@v7.17.10
#!RemoteAsset:  sha256:dbdf75b44a7721651c8dc5a813cefc6da9edec481e6b89cfa85ae59ae0fd0ba9
Source0:        https://proxy.golang.org/github.com/elastic/go-elasticsearch/v7/@v/v7.17.10.zip#/module-0-v7.17.10.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep the fingerprint fixture valid without changing production TLS checks.
Patch2001:      2001-use-fixture-time-for-fingerprint-test.patch

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
Go-elasticsearch is the official Go client for Elasticsearch. This package
provides the version 7 API.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/elastic/go-elasticsearch/v7"
cp -a "module-0/github.com/elastic/go-elasticsearch/v7@v7.17.10/." "gopath/src/github.com/elastic/go-elasticsearch/v7/"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v7@v7.17.10/.github/license-header.txt" "licenses/module-0/.github/license-header.txt"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v7@v7.17.10/.github/workflows/license.yml" "licenses/module-0/.github/workflows/license.yml"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v7@v7.17.10/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/elastic/go-elasticsearch/v7" < "%{PATCH2001}"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
# Legacy examples pass dynamic format strings rejected by current Go vet.
%{__go} test %{go_test_flags_default} -vet=off "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
