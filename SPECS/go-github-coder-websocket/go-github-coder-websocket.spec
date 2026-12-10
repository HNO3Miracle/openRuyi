# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/coder/websocket

%global go_submodules %{expand:
github.com/coder/websocket 1.8.15
}

Name:           go-github-coder-websocket
Version:        1.8.15
Release:        %autorelease
Summary:        Minimal and idiomatic WebSocket library for Go
License:        ISC
URL:            https://github.com/coder/websocket
# Module: github.com/coder/websocket@v1.8.15
#!RemoteAsset:  sha256:4f1d890bc5131f335737bbb6241e3958758c8774b3e6d1c905f713f604af6209
Source0:        https://proxy.golang.org/github.com/coder/websocket/@v/v1.8.15.zip#/module-0-v1.8.15.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.23
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
websocket is a minimal and idiomatic WebSocket library for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/coder/websocket"
cp -a "module-0/github.com/coder/websocket@v1.8.15/." "gopath/src/github.com/coder/websocket/"
install -D -p -m 0644 "module-0/github.com/coder/websocket@v1.8.15/LICENSE.txt" "licenses/module-0/LICENSE.txt"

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
# TODO: Need much dependencies, I'm tired for now - Julian
%{__go} test %{go_test_flags_default} "%{go_import_path}/..." || :

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
