# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/buger/jsonparser

%global go_submodules %{expand:
github.com/buger/jsonparser 1.2.0
}

Name:           go-github-buger-jsonparser
Version:        1.2.0
Release:        %autorelease
Summary:        One of the fastest alternative JSON parser for Go that does not require schema
License:        MIT
URL:            https://github.com/buger/jsonparser
# Module: github.com/buger/jsonparser@v1.2.0
#!RemoteAsset:  sha256:e14fdde5ed2da541b69fd235075e1436a8188e78e52445840c4268794f359093
Source0:        https://proxy.golang.org/github.com/buger/jsonparser/@v/v1.2.0.zip#/module-0-v1.2.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
Alternative JSON parser for Go (10x times faster standard library)

It does not require you to know the structure of the payload (eg. create
structs), and allows accessing fields by providing the path to them. It
is up to **10 times faster** than standard encoding/json package
(depending on payload size and usage), **allocates no memory**. See
benchmarks below.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/buger/jsonparser"
cp -a "module-0/github.com/buger/jsonparser@v1.2.0/." "gopath/src/github.com/buger/jsonparser/"
install -D -p -m 0644 "module-0/github.com/buger/jsonparser@v1.2.0/LICENSE" "licenses/module-0/LICENSE"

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
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/buger/jsonparser/benchmark')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
