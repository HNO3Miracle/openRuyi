# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/jcmturner/goidentity/v6

%global go_submodules %{expand:
github.com/jcmturner/goidentity/v6 6.0.1
}

Name:           go-github-jcmturner-goidentity-v6
Version:        6.0.1
Release:        %autorelease
Summary:        Interface for authenticated identities in Go
License:        Apache-2.0
URL:            https://github.com/jcmturner/goidentity
# Module: github.com/jcmturner/goidentity/v6@v6.0.1
#!RemoteAsset:  sha256:243e6fd6ea9f3094eea32c55febade6d8aaa1b563db655b0c5327940e4719beb
Source0:        https://proxy.golang.org/github.com/jcmturner/goidentity/v6/@v/v6.0.1.zip#/module-0-v6.0.1.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/hashicorp/go-uuid)
BuildRequires:  go(github.com/stretchr/testify/assert)

Requires:       go(github.com/hashicorp/go-uuid)

%description
Goidentity defines a standard interface for authenticated identities and
their attributes.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/jcmturner/goidentity/v6"
cp -a "module-0/github.com/jcmturner/goidentity/v6@v6.0.1/." "gopath/src/github.com/jcmturner/goidentity/v6/"
install -D -p -m 0644 "module-0/github.com/jcmturner/goidentity/v6@v6.0.1/LICENSE" "licenses/module-0/LICENSE"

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
