# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/Masterminds/squirrel

%global go_submodules %{expand:
github.com/Masterminds/squirrel 1.4.0
}

Name:           go-github-masterminds-squirrel
Version:        1.4.0
Release:        %autorelease
Summary:        Fluent SQL query builder for Go
License:        MIT
URL:            https://github.com/Masterminds/squirrel
# Module: github.com/Masterminds/squirrel@v1.4.0
#!RemoteAsset:  sha256:ddfbe380d71c77b169700b6edd7e7e0cadaa21577680c1ccf360e29dc7b9ed2a
Source0:        https://proxy.golang.org/github.com/!masterminds/squirrel/@v/v1.4.0.zip#/module-0-v1.4.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  gcc
BuildRequires:  unzip
BuildRequires:  go(github.com/lann/builder)
BuildRequires:  go(github.com/stretchr/testify/assert)
Requires:       go(github.com/lann/builder)

%description
Fluent SQL query builder for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/Masterminds/squirrel"
cp -a "module-0/github.com/Masterminds/squirrel@v1.4.0/." "gopath/src/github.com/Masterminds/squirrel/"
install -D -p -m 0644 "module-0/github.com/Masterminds/squirrel@v1.4.0/LICENSE.txt" "licenses/module-0/LICENSE.txt"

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
