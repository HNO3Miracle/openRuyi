# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/jcmturner/rpc/v2

%global go_submodules %{expand:
github.com/jcmturner/rpc/v2 2.0.3
}

Name:           go-github-jcmturner-rpc-v2
Version:        2.0.3
Release:        %autorelease
Summary:        Microsoft RPC and NDR implementation for Go
License:        Apache-2.0
URL:            https://github.com/jcmturner/rpc
# Module: github.com/jcmturner/rpc/v2@v2.0.3
#!RemoteAsset:  sha256:90c595355e5e2c9dc1e1ae71a88491a04c34d8791180098da103217cbf5f5574
Source0:        https://proxy.golang.org/github.com/jcmturner/rpc/v2/@v/v2.0.3.zip#/module-0-v2.0.3.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(golang.org/x/net/http2/hpack)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/jcmturner/rpc/v2) = 2.0.3

Requires:       go(golang.org/x/net/http2/hpack)

%description
Rpc implements Microsoft RPC data types and Network Data Representation
encoding for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/jcmturner/rpc/v2"
cp -a "module-0/github.com/jcmturner/rpc/v2@v2.0.3/." "gopath/src/github.com/jcmturner/rpc/v2/"
install -D -p -m 0644 "module-0/github.com/jcmturner/rpc/v2@v2.0.3/LICENSE" "licenses/module-0/LICENSE"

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
