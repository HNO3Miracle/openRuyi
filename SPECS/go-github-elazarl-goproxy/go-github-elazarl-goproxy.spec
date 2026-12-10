# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/elazarl/goproxy

%global go_submodules %{expand:
github.com/elazarl/goproxy 1.9.1
}

Name:           go-github-elazarl-goproxy
Version:        1.9.1
Release:        %autorelease
Summary:        Customizable HTTP/HTTPS proxy library for Go
License:        BSD-3-Clause
URL:            https://github.com/elazarl/goproxy
# Module: github.com/elazarl/goproxy@v1.9.1
#!RemoteAsset:  sha256:48b4c4ae121327f4550f1f7d9d8579b53a5d1c177af5729c832c3c9d9cc074ec
Source0:        https://proxy.golang.org/github.com/elazarl/goproxy/@v/v1.9.1.zip#/module-0-v1.9.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/coder/websocket)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/net/http2)
Requires:       go(golang.org/x/net/http2)

%description
goproxy is a Go library for building customizable HTTP and HTTPS proxy
servers. It provides hooks for request and response manipulation, CONNECT
handling, MITM proxying, and custom transports.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/elazarl/goproxy"
cp -a "module-0/github.com/elazarl/goproxy@v1.9.1/." "gopath/src/github.com/elazarl/goproxy/"
install -D -p -m 0644 "module-0/github.com/elazarl/goproxy@v1.9.1/LICENSE" "licenses/module-0/LICENSE"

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
# Nested Go modules have their own module path/dependencies. The main package
# tests are also not hermetic in OBS: TestHttpProxyAddrsFromEnv uses
# process-wide proxy environment caching, and TestSimpleHttpRequest binds fixed
# localhost:5000. - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/elazarl/goproxy|github\.com/elazarl/goproxy/examples.*|github\.com/elazarl/goproxy/ext.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
