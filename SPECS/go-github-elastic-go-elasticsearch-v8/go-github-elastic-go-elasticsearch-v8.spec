# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/elastic/go-elasticsearch

%global go_submodules %{expand:
github.com/elastic/go-elasticsearch/v8 8.19.7
}

Name:           go-github-elastic-go-elasticsearch-v8
Version:        8.19.7
Release:        %autorelease
Summary:        Official Go client for Elasticsearch 8
License:        Apache-2.0
URL:            https://github.com/elastic/go-elasticsearch
# Module: github.com/elastic/go-elasticsearch/v8@v8.19.7
#!RemoteAsset:  sha256:d3420480e036a227d8f10947dee2cb433a70129b8340c3a3bf0669906c5d8978
Source0:        https://proxy.golang.org/github.com/elastic/go-elasticsearch/v8/@v/v8.19.7.zip#/module-0-v8.19.7.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep the disabled-drain test independent of net/http's small-body draining.
Patch2002:      2002-tests-exceed-HTTP-transport-drain-limit.patch

BuildRequires:  go >= 1.21
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/elastic/elastic-transport-go/v8/elastictransport)
BuildRequires:  go(github.com/elastic/elastic-transport-go/v8/elastictransport/version)
BuildRequires:  go(go.opentelemetry.io/otel/trace)

Requires:       go(github.com/elastic/elastic-transport-go/v8/elastictransport)
Requires:       go(github.com/elastic/elastic-transport-go/v8/elastictransport/version)
Requires:       go(go.opentelemetry.io/otel/trace)

%description
Go-elasticsearch is the official Go client for Elasticsearch. This package
provides the version 8 API.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/elastic/go-elasticsearch/v8"
cp -a "module-0/github.com/elastic/go-elasticsearch/v8@v8.19.7/." "gopath/src/github.com/elastic/go-elasticsearch/v8/"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v8@v8.19.7/.github/license-header.txt" "licenses/module-0/.github/license-header.txt"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v8@v8.19.7/.github/workflows/license.yml" "licenses/module-0/.github/workflows/license.yml"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v8@v8.19.7/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v8@v8.19.7/NOTICE" "licenses/module-0/NOTICE"
install -D -p -m 0644 "module-0/github.com/elastic/go-elasticsearch/v8@v8.19.7/typedapi/types/license.go" "licenses/module-0/typedapi/types/license.go"

patch -p1 -d "gopath/src/github.com/elastic/go-elasticsearch/v8" < "%{PATCH2002}"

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
%{__go} test %{go_test_flags_default} "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
