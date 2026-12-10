# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/vmihailenco/msgpack

%global go_submodules %{expand:
github.com/vmihailenco/msgpack/v5 5.4.1
}

Name:           go-github-vmihailenco-msgpack-v5
Version:        5.4.1
Release:        %autorelease
Summary:        msgpack.org[Go] MessagePack encoding for Golang
License:        BSD-2-Clause
URL:            https://github.com/vmihailenco/msgpack
# Module: github.com/vmihailenco/msgpack/v5@v5.4.1
#!RemoteAsset:  sha256:f966b8091c59efce1b44e265097f239be5d4174a827be0a5debebae09517d2b8
Source0:        https://proxy.golang.org/github.com/vmihailenco/msgpack/v5/@v/v5.4.1.zip#/module-0-v5.4.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.19
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/stretchr/testify/suite)
BuildRequires:  go(github.com/vmihailenco/tagparser/v2)
Requires:       go(github.com/vmihailenco/tagparser/v2)

%description
MessagePack encoding for Golang

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/vmihailenco/msgpack/v5"
cp -a "module-0/github.com/vmihailenco/msgpack/v5@v5.4.1/." "gopath/src/github.com/vmihailenco/msgpack/v5/"
install -D -p -m 0644 "module-0/github.com/vmihailenco/msgpack/v5@v5.4.1/LICENSE" "licenses/module-0/LICENSE"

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
