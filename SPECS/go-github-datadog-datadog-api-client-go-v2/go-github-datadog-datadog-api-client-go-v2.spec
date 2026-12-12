# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/DataDog/datadog-api-client-go

%global go_submodules %{expand:
github.com/DataDog/datadog-api-client-go/v2 2.64.0
}

Name:           go-github-datadog-datadog-api-client-go-v2
Version:        2.64.0
Release:        %autorelease
Summary:        Datadog API client for Go
License:        Apache-2.0
URL:            https://github.com/DataDog/datadog-api-client-go
# Module: github.com/DataDog/datadog-api-client-go/v2@v2.64.0
#!RemoteAsset:  sha256:fdec6dbea065a33f27809fde47ab36d008074b32146255ee2f038e7588e539bb
Source0:        https://proxy.golang.org/github.com/!data!dog/datadog-api-client-go/v2/@v/v2.64.0.zip#/module-0-v2.64.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.22
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/DataDog/zstd)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(golang.org/x/oauth2)

Requires:       go(github.com/DataDog/zstd)
Requires:       go(github.com/google/uuid)
Requires:       go(golang.org/x/oauth2)

%description
This package provides the generated Go clients and shared types for Datadog
API v1 and v2 endpoints.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/DataDog/datadog-api-client-go/v2"
cp -a "module-0/github.com/DataDog/datadog-api-client-go/v2@v2.64.0/." "gopath/src/github.com/DataDog/datadog-api-client-go/v2/"
install -D -p -m 0644 "module-0/github.com/DataDog/datadog-api-client-go/v2@v2.64.0/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/DataDog/datadog-api-client-go/v2@v2.64.0/LICENSE-3rdparty.csv" "licenses/module-0/LICENSE-3rdparty.csv"
install -D -p -m 0644 "module-0/github.com/DataDog/datadog-api-client-go/v2@v2.64.0/NOTICE" "licenses/module-0/NOTICE"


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
# Generated example directories contain multiple standalone main programs.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/DataDog/datadog-api-client-go/v2/examples.*|github\.com/DataDog/datadog-api-client-go/examples.*/v2')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
