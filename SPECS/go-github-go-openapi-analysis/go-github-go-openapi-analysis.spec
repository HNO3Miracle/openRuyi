# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/go-openapi/analysis

%global go_submodules %{expand:
github.com/go-openapi/analysis 0.25.0
github.com/go-openapi/analysis/internal/testintegration 0.25.0
}

Name:           go-github-go-openapi-analysis
Version:        0.25.0
Release:        %autorelease
Summary:        OpenAPI 2.0 specification analysis toolkit
License:        Apache-2.0
URL:            https://github.com/go-openapi/analysis
# Module: github.com/go-openapi/analysis@v0.25.0
#!RemoteAsset:  sha256:5873fec759c407282d9681a6787be38523e7754be10d9e4a187ffd0dd12a9538
Source0:        https://proxy.golang.org/github.com/go-openapi/analysis/@v/v0.25.0.zip#/module-0-v0.25.0.zip
# Module: github.com/go-openapi/analysis/internal/testintegration@v0.25.0
#!RemoteAsset:  sha256:4006fe8432225266462dd81366c1cd1215504e0c7193f12a231c8bf634fed012
Source1:        https://proxy.golang.org/github.com/go-openapi/analysis/internal/testintegration/@v/v0.25.0.zip#/module-1-v0.25.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# The patched test fetches a remote CloudEvents fixture unless explicitly enabled.
# https://github.com/go-openapi/analysis/pull/222
Patch2000:      2000-tests-require-opt-in-for-remote-fixture.patch

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/go-openapi/jsonpointer)
BuildRequires:  go(github.com/go-openapi/spec)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/go-openapi/swag/jsonutils)
BuildRequires:  go(github.com/go-openapi/swag/loading)
BuildRequires:  go(github.com/go-openapi/swag/mangling)
BuildRequires:  go(github.com/go-openapi/testify/v2/assert)
BuildRequires:  go(github.com/go-openapi/testify/v2/require)
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/language)

Requires:       go(github.com/go-openapi/jsonpointer)
Requires:       go(github.com/go-openapi/spec)
Requires:       go(github.com/go-openapi/strfmt)
Requires:       go(github.com/go-openapi/swag/jsonutils)
Requires:       go(github.com/go-openapi/swag/loading)
Requires:       go(github.com/go-openapi/swag/mangling)
Requires:       go(github.com/go-openapi/testify/v2/require)
Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)

%description
Analysis provides tools to inspect, flatten, merge, compare, and repair
OpenAPI 2.0 specification documents.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/go-openapi/analysis"
cp -a "module-0/github.com/go-openapi/analysis@v0.25.0/." "gopath/src/github.com/go-openapi/analysis/"
install -D -p -m 0644 "module-0/github.com/go-openapi/analysis@v0.25.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/go-openapi/analysis/internal/testintegration"
cp -a "module-1/github.com/go-openapi/analysis/internal/testintegration@v0.25.0/." "gopath/src/github.com/go-openapi/analysis/internal/testintegration/"
install -D -p -m 0644 "module-1/github.com/go-openapi/analysis/internal/testintegration@v0.25.0/LICENSE" "licenses/module-1/LICENSE"

patch -p1 -d "gopath/src/github.com/go-openapi/analysis" < "%{PATCH2000}"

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
