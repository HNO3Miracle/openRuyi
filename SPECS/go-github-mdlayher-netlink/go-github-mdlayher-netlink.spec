# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/mdlayher/netlink

%global go_submodules %{expand:
github.com/mdlayher/netlink 1.11.2
}

Name:           go-github-mdlayher-netlink
Version:        1.11.2
Release:        %autorelease
Summary:        Low-level access to Linux netlink sockets for Go
License:        MIT
URL:            https://github.com/mdlayher/netlink
# Module: github.com/mdlayher/netlink@v1.11.2
#!RemoteAsset:  sha256:2fbb8a5962c22dfdeaecd18bc2a1215e863bfcfa2ba1a28a3703ce0ae014ba4a
Source0:        https://proxy.golang.org/github.com/mdlayher/netlink/@v/v1.11.2.zip#/module-0-v1.11.2.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/mdlayher/socket)
BuildRequires:  go(golang.org/x/net/bpf)
BuildRequires:  go(golang.org/x/sys/cpu)
BuildRequires:  go(golang.org/x/sys/unix)

Requires:       go(github.com/mdlayher/socket)
Requires:       go(golang.org/x/net/bpf)
Requires:       go(golang.org/x/sys/unix)

%description
Netlink provides low-level access to Linux netlink sockets and their message
encoding from Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/mdlayher/netlink"
cp -a "module-0/github.com/mdlayher/netlink@v1.11.2/." "gopath/src/github.com/mdlayher/netlink/"
install -D -p -m 0644 "module-0/github.com/mdlayher/netlink@v1.11.2/LICENSE.md" "licenses/module-0/LICENSE.md"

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
# Privileged integration support imports nftables, which requires netlink and
# would create a clean-build dependency cycle. Root integration tests also
# require stable access to the worker's kernel netlink resources.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/mdlayher/netlink|github\.com/mdlayher/netlink/internal/integration.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
